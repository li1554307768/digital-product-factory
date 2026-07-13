import json
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from digital_product_factory.factory import (  # noqa: E402
    BriefValidationError,
    build_product,
    load_brief,
)


VALID_BRIEF = {
    "name": "Focus Planner",
    "audience": "independent creators",
    "problem": "turning scattered ideas into a weekly plan",
    "format": "printable PDF planner",
    "promise": "plan a focused week in ten minutes",
    "features": ["weekly priorities", "daily focus blocks"],
    "keywords": ["focus planner", "weekly planner"],
}


class FactoryTests(unittest.TestCase):
    def test_load_brief_rejects_missing_required_field(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            brief_path = Path(temp_dir) / "brief.json"
            invalid_brief = dict(VALID_BRIEF)
            del invalid_brief["audience"]
            brief_path.write_text(json.dumps(invalid_brief), encoding="utf-8")

            with self.assertRaisesRegex(BriefValidationError, "audience"):
                load_brief(brief_path)

    def test_load_brief_rejects_empty_feature_list(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            brief_path = Path(temp_dir) / "brief.json"
            invalid_brief = dict(VALID_BRIEF, features=[])
            brief_path.write_text(json.dumps(invalid_brief), encoding="utf-8")

            with self.assertRaisesRegex(BriefValidationError, "features"):
                load_brief(brief_path)

    def test_build_product_creates_a_complete_product_pack(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            brief_path = root / "brief.json"
            output_dir = root / "output"
            brief_path.write_text(json.dumps(VALID_BRIEF), encoding="utf-8")

            created_files = build_product(brief_path, output_dir)

            self.assertEqual(
                {path.name for path in created_files},
                {
                    "product-brief.md",
                    "store-listing.md",
                    "launch-checklist.md",
                    "manifest.json",
                },
            )
            listing = (output_dir / "store-listing.md").read_text(encoding="utf-8")
            self.assertIn("Focus Planner", listing)
            self.assertIn("independent creators", listing)
            self.assertIn("focus planner", listing)

            manifest = json.loads(
                (output_dir / "manifest.json").read_text(encoding="utf-8")
            )
            self.assertEqual(manifest["project"], "Focus Planner")
            self.assertEqual(len(manifest["generated_files"]), 3)


if __name__ == "__main__":
    unittest.main()
