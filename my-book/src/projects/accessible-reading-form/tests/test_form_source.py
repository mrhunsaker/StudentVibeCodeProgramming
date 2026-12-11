import pathlib
import unittest


PROJECT = pathlib.Path(__file__).resolve().parents[1]


class ReadingFormSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (PROJECT / "index.html").read_text(encoding="utf-8")
        cls.javascript = (PROJECT / "app.js").read_text(encoding="utf-8")

    def test_document_language_and_title(self):
        self.assertIn('<html lang="en">', self.html)
        self.assertIn("<title>Reading Session Log</title>", self.html)

    def test_main_heading_and_semantic_form(self):
        self.assertIn("<main>", self.html)
        self.assertIn("<h1>Reading Session Log</h1>", self.html)
        self.assertIn('<form id="reading-form"', self.html)

    def test_all_controls_have_explicit_labels(self):
        for control_id in ("reading-title", "minutes", "reading-note"):
            self.assertIn(f'for="{control_id}"', self.html)
            self.assertIn(f'id="{control_id}"', self.html)

    def test_validation_messages_are_associated_with_fields(self):
        self.assertIn('aria-describedby="title-error"', self.html)
        self.assertIn('aria-describedby="minutes-error"', self.html)
        self.assertIn('id="title-error"', self.html)
        self.assertIn('id="minutes-error"', self.html)
        self.assertIn('id="form-status" role="status"', self.html)
        self.assertIn('setAttribute("aria-invalid", "true")', self.javascript)

    def test_focus_indicator_and_responsive_rule_exist(self):
        css = (PROJECT / "styles.css").read_text(encoding="utf-8")
        self.assertIn(":focus-visible", css)
        self.assertIn("@media", css)
        self.assertIn("max-width", css)

    def test_user_input_is_inserted_as_text(self):
        self.assertIn("summary.textContent", self.javascript)
        self.assertIn("noteText.textContent", self.javascript)
        self.assertNotIn("innerHTML", self.javascript)

    def test_no_network_submission_or_remote_script(self):
        self.assertNotIn("fetch(", self.javascript)
        self.assertNotIn("XMLHttpRequest", self.javascript)
        self.assertNotIn("<form action=", self.html)
        self.assertNotIn("http://", self.html)
        self.assertNotIn("https://", self.html)


if __name__ == "__main__":
    unittest.main()
