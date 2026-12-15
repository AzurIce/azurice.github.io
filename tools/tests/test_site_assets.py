import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import site_assets


class SiteAssetTests(unittest.TestCase):
    def test_asset_extension_contributes_before_template_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "site/styles/uno.css"
            source.parent.mkdir(parents=True)
            source.write_text(".nav-btn { display: flex; }")
            compile_request = {"version": 2, "event": "before_compile", "root": directory, "documents": {"index.md": "Home"}}
            self.assertEqual(site_assets.prepare(compile_request), {})
            template_request = {"version": 2, "event": "before_template", "root": directory,
                                "pages": [], "data": {"keep": 1}, "files": {"existing.txt": {"text": "old"}}}
            response = subprocess.run([sys.executable, str(ROOT / "tools/site_assets.py")],
                                      input=json.dumps(template_request) + "\n", capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(response.stdout), {
                "version": 2,
                "event": "before_template",
                "files": {
                    "existing.txt": {"text": "old"},
                    "css/uno.css": {"text": ".nav-btn { display: flex; }"},
                },
            })
            self.assertFalse((root / "target/site-static").exists())
            source.write_text(".nav-btn { display: grid; }")
            self.assertEqual(site_assets.prepare(template_request)["files"]["css/uno.css"],
                             {"text": ".nav-btn { display: grid; }"})
            source.unlink()
            with self.assertRaises(FileNotFoundError):
                site_assets.prepare(template_request)

    def test_unsupported_protocol_fails(self):
        with self.assertRaisesRegex(ValueError, "protocol"):
            site_assets.prepare({"version": 1, "stage": "prepare"})

    @unittest.skipUnless((ROOT / "target/notist-site/index.html").exists(), "build first")
    def test_published_legacy_css_and_load_order(self):
        output = ROOT / "target/notist-site"
        self.assertEqual((output / "css/uno.css").read_bytes(),
                         (ROOT / "site/styles/uno.css").read_bytes())
        html = (output / "index.html").read_text()
        self.assertLess(html.index('href="/css/uno.css"'), html.index('href="/main.css"'))
        css = (output / "main.css").read_text()
        # Rules absent from the former hand-port verify original SCSS is compiled.
        self.assertIn(".markdown blockquote cite", css)
        self.assertIn(".markdown figure figcaption", css)
