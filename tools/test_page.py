"""Contract tests for index.html: the page must keep working for everyone."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class PageContract(unittest.TestCase):
    def test_language_and_title(self):
        self.assertIn('<html lang="en" class="nojs">', HTML)
        self.assertRegex(HTML, r"<title>[^<]+</title>")

    def test_toggle_is_a_real_button_with_state(self):
        self.assertRegex(HTML, r'<button[^>]*id="toggle"[^>]*aria-pressed="(true|false)"')

    def test_marks_are_hidden_from_screen_readers(self):
        self.assertRegex(HTML, r'<svg id="ink"[^>]*aria-hidden="true"')

    def test_toggle_hidden_without_javascript(self):
        # a button that does nothing without JS is worse than no button
        self.assertIn(".nojs .toggle { display: none; }", HTML)
        self.assertIn("document.documentElement.classList.remove('nojs')", HTML)

    def test_notes_show_without_javascript(self):
        # notes are visible by default; JS hides them unless ?as=woman
        self.assertRegex(HTML, r'<body class="woman"')

    def test_no_third_party_requests(self):
        for tag in re.findall(r"<(?:link|script|img|iframe)\b[^>]*>", HTML):
            self.assertNotRegex(tag, r'(src|href)="https?://', tag)
        for url in re.findall(r"url\(([^)]+)\)", HTML):
            self.assertFalse(url.strip("'\"").startswith("http"), url)
        self.assertNotIn("fonts.googleapis", HTML)

    def test_font_is_local_and_exists(self):
        m = re.search(r"@font-face\s*{[^}]*url\(([^)]+)\)", HTML)
        self.assertIsNotNone(m)
        self.assertTrue((ROOT / m.group(1).strip("'\"")).is_file())

    def test_every_step_has_one_line(self):
        steps = re.findall(r'<section class="step" data-step="(\d+)">(.*?)</section>', HTML, re.S)
        self.assertEqual([s for s, _ in steps], [str(i) for i in range(11)])
        for n, body in steps:
            self.assertEqual(len(re.findall(r'<p class="line">', body)), 1, f"step {n}")

    def test_quotes_links_point_at_real_step_files(self):
        links = re.findall(r'href="([^"]*steps/[^"]+)">quotes</a>', HTML)
        self.assertEqual(len(links), 11)
        for href in links:
            self.assertTrue(href.startswith("https://github.com/dotruru/not-awesome-adhd/blob/main/steps/"), href)
            self.assertTrue((ROOT / "steps" / href.rsplit("/", 1)[1]).is_file(), href)

    def test_share_preview(self):
        self.assertIn('property="og:title"', HTML)
        self.assertIn('<meta property="og:image" content="https://dotruru.github.io/not-awesome-adhd/assets/og.png">', HTML)
        self.assertIn('<meta property="og:url" content="https://dotruru.github.io/not-awesome-adhd/">', HTML)
        self.assertTrue((ROOT / "assets/og.png").is_file())

    def test_ink_contrast_meets_aa(self):
        ink = re.search(r"--ink:\s*#([0-9a-f]{6})", HTML).group(1)
        paper = re.search(r"--paper:\s*#([0-9a-f]{6})", HTML).group(1)

        def lum(h):
            c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
            c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

        a, b = sorted([lum(ink), lum(paper)])
        self.assertGreaterEqual((b + 0.05) / (a + 0.05), 4.5)

    def test_ink_layer_is_reset_before_measuring(self):
        # the svg sits inside .page; measuring before shrinking it lets it only ever grow
        draw = re.search(r"function draw\(\) {(.*?)\n}", HTML, re.S).group(1)
        reset = draw.find("svg.setAttribute('width', 0)")
        measure = draw.find("page.scrollWidth")
        self.assertNotEqual(reset, -1)
        self.assertLess(reset, measure)

    def test_grain_is_light_enough_for_contrast(self):
        opacity = float(re.search(r"body::before {[^}]*opacity: ([.\d]+)", HTML).group(1))
        self.assertLessEqual(opacity, 0.10)

    def test_signed_and_dated(self):
        self.assertIn("- dotruru.", HTML)
        self.assertIn("checked 11 dec 2026", HTML)


if __name__ == "__main__":
    unittest.main()
