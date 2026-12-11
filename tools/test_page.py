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

    def test_toggle_hidden_without_javascript(self):
        # a button that does nothing without JS is worse than no button
        self.assertIn(".nojs .toggle { display: none; }", HTML)
        self.assertIn("document.documentElement.classList.remove('nojs')", HTML)

    def test_notes_show_without_javascript(self):
        self.assertIn(".nojs .wnote { display: grid; }", HTML)

    def test_no_third_party_requests(self):
        for tag in re.findall(r"<(?:link|script|img|iframe)\b[^>]*>", HTML):
            self.assertNotRegex(tag, r'(src|href)="https?://', tag)
        for url in re.findall(r"url\(([^)]+)\)", HTML):
            self.assertFalse(url.strip("'\"").startswith("http"), url)
        self.assertNotIn("fonts.googleapis", HTML)

    def test_every_font_and_picture_is_local_and_exists(self):
        files = re.findall(r"url\(([^)]+)\)", HTML) + re.findall(r'<img[^>]*src="([^"]+)"', HTML)
        self.assertGreater(len(files), 15)
        for f in files:
            self.assertTrue((ROOT / f.strip("'\"")).is_file(), f)

    def test_every_picture_has_alt_and_size(self):
        for tag in re.findall(r"<img\b[^>]*>", HTML):
            self.assertRegex(tag, r'alt="[^"]*"', tag)
            self.assertRegex(tag, r'width="\d+" height="\d+"', tag)

    def test_every_picture_is_credited(self):
        credits = (ROOT / "assets/CREDITS.md").read_text(encoding="utf-8")
        for f in set(re.findall(r'<img[^>]*src="assets/art/([^"]+)"', HTML)):
            self.assertIn(f"`{f}`", credits)

    def test_every_step_has_one_heading_and_a_contents_link(self):
        steps = re.findall(r'<section class="step" data-step="(\d+)" id="step-\1">(.*?)</section>', HTML, re.S)
        self.assertEqual([s for s, _ in steps], [str(i) for i in range(11)])
        for n, body in steps:
            self.assertEqual(len(re.findall(r"<h2>", body)), 1, f"step {n}")
            self.assertEqual(HTML.count(f'href="#step-{n}"'), 1, f"step {n}")

    def test_every_step_says_what_happens_and_what_to_do(self):
        for n, body in re.findall(r'<section class="step" data-step="(\d+)"[^>]*>(.*?)</section>', HTML, re.S):
            labels = re.findall(r"<h3[^>]*>([^<]+)</h3>", body)
            self.assertEqual(labels[:2], ["What happens", "What to do"], f"step {n}")
            self.assertLessEqual(set(labels[2:]), {"Good to know"}, f"step {n}")

    def test_only_what_to_do_is_highlighted(self):
        self.assertEqual(set(re.findall(r'<h3 class="do">([^<]+)</h3>', HTML)), {"What to do"})
        self.assertNotIn("<h3>What to do</h3>", HTML)

    def test_progress_bar_has_one_part_per_numbered_step(self):
        pips = re.search(r'<div class="pips" aria-hidden="true">((?:<i></i>)+)</div>', HTML)[1]
        self.assertEqual(pips.count("<i>"), 8)  # steps 0 to 7; 8 onwards are "other situations"
        self.assertIn('href="#steps" id="where" hidden', HTML)
        self.assertIn('id="steps"', HTML)

    def test_text_follows_the_readers_text_size(self):
        css = re.search(r"<style>(.*?)</style>", HTML, re.S)[1].split("@media print")[0]
        sizes = re.findall(r"font-size: ([^;}]+)|font: (?:italic |400 )*([^/ ]+)", css)
        fixed = {a or b for a, b in sizes if re.fullmatch(r"\d+px", a or b)}
        self.assertLessEqual(fixed, {"20px", "24px", "34px"})  # only the names on the map

    def test_every_cropped_picture_says_what_to_keep_in_view(self):
        for tag in re.findall(r'<div class="(?:left|face)">\s*(<img[^>]+>)', HTML):
            self.assertIn("--y0:", tag)

    def test_sentences_stay_short(self):
        for main in re.findall(r'<div class="main">(.*?)</div>\s*<(?:aside|p class="src")', HTML, re.S):
            text = re.sub(r"<[^>]+>", "", re.sub(r"</(p|h2|h3)>", ". ", main))
            for sentence in re.split(r"(?<=[.?!:])\s+", text):
                self.assertLessEqual(len(sentence.split()), 30, sentence)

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

    def test_signed_and_dated(self):
        self.assertIn("— dotruru", HTML)
        self.assertIn("Checked 11 Dec 2026", HTML)


if __name__ == "__main__":
    unittest.main()
