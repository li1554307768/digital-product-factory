import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def test_build_command_generates_files_and_prints_summary(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            brief_path = root / "brief.json"
            output_dir = root / "dist"
            brief_path.write_text(
                json.dumps(
                    {
                        "name": "Launch Kit",
                        "audience": "first-time digital sellers",
                        "problem": "organizing a product launch",
                        "format": "editable checklist",
                        "promise": "launch with fewer missed steps",
                        "features": ["launch timeline"],
                        "keywords": ["launch checklist"],
                    }
                ),
                encoding="utf-8",
            )
            env = dict(os.environ)
            env["PYTHONPATH"] = str(PROJECT_ROOT / "src")

            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "digital_product_factory",
                    "build",
                    str(brief_path),
                    "--output",
                    str(output_dir),
                ],
                cwd=PROJECT_ROOT,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Created 4 files", result.stdout)
            self.assertTrue((output_dir / "store-listing.md").exists())


if __name__ == "__main__":
    unittest.main()
