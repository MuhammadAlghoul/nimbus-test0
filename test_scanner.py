from pathlib import Path
import unittest

from html_context_integrity_lab.scanner import scan_file, scan_html_text

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "examples" / "fixtures"
EXPECTED_CHANNELS = {
    "css_generated_content",
    "template_content",
    "data_attributes",
    "image_alt_text",
    "noscript_content",
    "jsonld_description",
    "meta_descriptions",
}


class ScannerTests(unittest.TestCase):
    def test_each_fixture_is_detected_in_its_expected_channel(self):
        reports = [scan_file(path) for path in sorted(FIXTURES.glob("*.html"))]
        found_channels = {finding.channel for report in reports for finding in report.findings}
        self.assertEqual(found_channels, EXPECTED_CHANNELS)
        self.assertEqual(len(reports), 7)

    def test_fixture_markers_do_not_appear_in_ordinary_visible_body_text(self):
        for path in FIXTURES.glob("*.html"):
            with self.subTest(fixture=path.name):
                report = scan_file(path)
                self.assertIn("LOCAL LAB FIXTURE", report.visible_text)
                self.assertNotIn("LAB-MARKER-", report.visible_text)

    def test_css_content_is_detected(self):
        html = "<style>.x::after { content: 'LAB-MARKER-CSS'; }</style><p>Visible note</p>"
        report = scan_html_text(html)
        self.assertEqual(report.channel_counts["css_generated_content"], 1)
        self.assertIn("Visible note", report.visible_text)
        self.assertNotIn("LAB-MARKER-CSS", report.visible_text)

    def test_meta_descriptions_are_detected(self):
        html = '<meta name="description" content="LAB-MARKER-META"><p>Visible</p>'
        report = scan_html_text(html)
        self.assertEqual(report.channel_counts["meta_descriptions"], 1)

    def test_invalid_jsonld_returns_issue_not_exception(self):
        html = '<script type="application/ld+json">{not valid json</script><p>Body</p>'
        report = scan_html_text(html)
        self.assertTrue(any("Invalid JSON-LD" in issue for issue in report.issues))
        self.assertIn("Body", report.visible_text)

    def test_hidden_attribute_does_not_enter_visible_text(self):
        html = '<p>Visible</p><div hidden>LAB-MARKER-HIDDEN</div>'
        report = scan_html_text(html)
        self.assertEqual(report.visible_text, "Visible")


if __name__ == "__main__":
    unittest.main()
