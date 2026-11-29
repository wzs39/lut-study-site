import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("content_audit", Path(__file__).resolve().parents[1] / "tools/audit_content.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ContentAuditTests(unittest.TestCase):
    def test_rejects_unlabelled_svg_and_unbalanced_details(self):
        parser = module.Audit()
        parser.feed('<details><svg><path d="M0 0"/></svg>')
        self.assertEqual(parser.details, 1)
        self.assertIn("SVG lacks viewBox", parser.errors)
        self.assertIn("SVG lacks accessible image semantics", parser.errors)

    def test_accessible_static_figure(self):
        parser = module.Audit()
        parser.feed('<details><summary>证明</summary><svg viewBox="0 0 10 10" role="img" aria-label="集合区域"></svg></details>')
        self.assertEqual(parser.details, 0)
        self.assertEqual(parser.errors, [])

if __name__ == "__main__": unittest.main()
