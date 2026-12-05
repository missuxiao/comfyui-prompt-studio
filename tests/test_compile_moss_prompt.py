import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts.compile_moss_prompt import compile_prompt, main


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "compile_moss_prompt.py"


def layout_draft():
    return {
        "width": 64,
        "height": 32,
        "bbox_coord_space": "abs",
        "bbox_format": "xyxy",
        "summary": {
            "caption": "A night ferry poster",
            "canvas": "single",
            "palette": ["navy", "cream"],
            "meta": ["screen print"],
        },
        "items": [
            {"label": "object", "caption": "Ferry", "bbox": [0, 16, 64, 32],
             "palette": ["navy"], "tags": ["silhouette"]},
            {"label": "character", "caption": "Passenger", "bbox": [31.5, 14.5, 33.1, 17.1]},
            {"label": "text", "caption": "Title and opening time", "bbox": [8, 2, 40, 14],
             "text": "夜航\n十二月四日\n二十时开场"},
        ],
    }


class CompilePromptTests(unittest.TestCase):
    def test_caption_preserves_text(self):
        caption = "  夜航  "
        self.assertEqual(compile_prompt({"caption": caption}), caption)

    def test_caption_rejects_empty_text_and_extra_fields(self):
        cases = [({"caption": ""}, "nonempty text"),
                 ({"caption": "Ferry", "extra": True}, "unknown fields")]
        for draft, message in cases:
            with self.subTest(draft=draft), self.assertRaisesRegex(ValueError, message):
                compile_prompt(draft)

    def test_layout_centers_coordinates_and_preserves_optional_fields_and_text(self):
        draft = layout_draft()
        expected_items = [
            dict(item, bbox=box)
            for item, box in zip(draft["items"], [[0, -32, 16, 32], [-2, -1, 2, 2], [-14, -24, -2, 8]])
        ]
        for canvas in ("single", "multi_panel", "collage"):
            with self.subTest(canvas=canvas):
                draft["summary"]["canvas"] = canvas
                result = compile_prompt(draft)
                self.assertIn(r"夜航\n十二月四日\n二十时开场", result)
                self.assertEqual(json.loads(result), {
                    "summary": draft["summary"],
                    "items": expected_items,
                    "bbox_coord_space": "abs_centralized",
                    "bbox_format": "yxyx",
                })

    def test_layout_rejects_invalid_dimensions(self):
        for dimension in ("width", "height"):
            for value in (18, 0, -16, 32.0, True):
                with self.subTest(dimension=dimension, value=value):
                    draft = layout_draft()
                    draft[dimension] = value
                    with self.assertRaisesRegex(ValueError, f"{dimension} must be a positive integer multiple of 16"):
                        compile_prompt(draft)

    def test_layout_rejects_invalid_boxes(self):
        cases = [([0, 0, 65, 32], "exceeds"), ([4, 2, 4, 6], "positive width and height"),
                 ([False, 0, 10, 10], "four finite numbers")]
        for box, message in cases:
            with self.subTest(box=box):
                draft = layout_draft()
                draft["items"][0]["bbox"] = box
                with self.assertRaisesRegex(ValueError, message):
                    compile_prompt(draft)

    def test_layout_requires_text_for_text_items(self):
        draft = layout_draft()
        del draft["items"][2]["text"]
        with self.assertRaisesRegex(ValueError, "require literal text"):
            compile_prompt(draft)


class CompilerCliTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.draft = Path(directory.name) / "draft.json"

    def run_cli(self, *args, encoding="utf-8"):
        env = dict(os.environ, PYTHONIOENCODING=encoding)
        return subprocess.run([sys.executable, str(SCRIPT), str(self.draft), *args],
                              capture_output=True, env=env, timeout=10)

    def test_stdout_is_utf8_with_utf8_and_gbk_startup_encodings(self):
        draft = layout_draft()
        draft["items"][2]["text"] += "\n🌙"
        self.draft.write_text(json.dumps(draft, ensure_ascii=False), encoding="utf-8")
        for encoding in ("utf-8", "gbk"):
            with self.subTest(encoding=encoding):
                result = self.run_cli(encoding=encoding)
                self.assertEqual(result.returncode, 0, result.stderr)
                text_item = json.loads(result.stdout.decode("utf-8"))["items"][2]
                self.assertEqual(text_item["text"], draft["items"][2]["text"])

    def test_output_file_and_stderr_are_utf8_with_gbk_startup_encoding(self):
        self.draft.write_text('{"caption": "夜航"}', encoding="utf-8")
        output = self.draft.with_name("夜航🌙.txt")
        result = self.run_cli("--output", str(output), encoding="gbk")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, b"")
        self.assertIn(f"Wrote {output}", result.stderr.decode("utf-8"))
        self.assertEqual(output.read_text(encoding="utf-8"), "夜航\n")

    def test_main_accepts_replacement_streams(self):
        self.draft.write_text('{"caption": "夜航"}', encoding="utf-8")
        with patch.object(sys, "argv", [str(SCRIPT), str(self.draft)]), \
             patch.object(sys, "stdout", io.StringIO()) as stdout, \
             patch.object(sys, "stderr", io.StringIO()) as stderr:
            main()
        self.assertEqual(stdout.getvalue(), "夜航\n")
        self.assertEqual(stderr.getvalue(), "")

    def test_cli_rejects_invalid_json(self):
        cases = [('{"caption":"one","caption":"two"}', "Duplicate JSON key: caption"),
                 ('{"caption":NaN}', "Invalid JSON number: NaN"),
                 ('{"caption":Infinity}', "Invalid JSON number: Infinity"),
                 ('{"caption":-Infinity}', "Invalid JSON number: -Infinity")]
        for source, message in cases:
            with self.subTest(source=source):
                self.draft.write_text(source, encoding="utf-8")
                result = self.run_cli()
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn(message, result.stderr.decode("utf-8"))

    def test_cli_does_not_overwrite_input(self):
        source = '{"caption":"夜航"}'
        self.draft.write_text(source, encoding="utf-8")
        result = self.run_cli("--output", str(self.draft))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(b"Output must be separate", result.stderr)
        self.assertEqual(self.draft.read_text(encoding="utf-8"), source)
