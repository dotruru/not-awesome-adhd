"""The page and steps/*.md must say the same thing, so a fix in one place can't leave the other stale."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from tools import check_sync

PAGE = """<main>
<section class="step" data-step="0">
  <div class="main">
    <p class="k">Step 0</p><h2>Do the ASRS</h2><p class="body">18 questions.</p>
  </div>
  <aside class="wnote"><div class="who"><img src="x.png" alt=""><b>As a woman</b></div><p>Screens can miss women.</p></aside>
  <p class="src">sources: <a href="x">kessler</a></p>
</section>
<section class="step" data-step="1">
  <div class="main"><p class="k">Step 1</p><h2>Write it down</h2></div>
</section>
</main>"""

MD0 = """# step 0

## on the page
**Step 0**

**Do the ASRS**

18 questions.

## the longer version
blah

## as a woman
Screens can miss women.

## sources
- x
"""
MD1 = "# step 1\n\n## on the page\n**Step 1**\n\n**write it down**\n\n## sources\n- y\n"


def repo(page=PAGE, files=None):
    d = Path(tempfile.mkdtemp())
    (d / "index.html").write_text(page)
    (d / "steps").mkdir()
    for name, text in (files if files is not None else {"00-screen.md": MD0, "01-write.md": MD1}).items():
        (d / "steps" / name).write_text(text)
    return d


def run(root):
    out = io.StringIO()
    with redirect_stdout(out):
        code = check_sync.main(root)
    return code, out.getvalue()


class CheckSync(unittest.TestCase):
    def test_normalise_ignores_tags_case_and_spacing(self):
        self.assertEqual(check_sync.normalise("<b>Step  0:</b>\n Do &amp; X"), "step 0: do & x")

    def test_normalise_ignores_markdown_strike_and_bold(self):
        self.assertEqual(check_sync.normalise("don't ~~ask nicely.~~ **say:**"), "don't ask nicely. say:")

    def test_normalise_reads_markdown_links_as_their_words(self):
        self.assertEqual(check_sync.normalise("fill in [this form](https://x.org/a).pdf"), "fill in this form.pdf")

    def test_page_steps_reads_main_and_note_without_label_or_sources(self):
        steps = check_sync.page_steps(PAGE)
        self.assertEqual(steps["0"], {"main": "step 0 do the asrs 18 questions.", "note": "screens can miss women."})
        self.assertEqual(steps["1"]["note"], "")

    def test_md_step_reads_sections(self):
        self.assertEqual(check_sync.md_step(MD1), {"main": "step 1 write it down", "note": ""})

    def test_md_note_is_first_paragraph_only(self):
        md = "## on the page\nx\n\n## as a woman\nshort note.\n\nlonger explanation here.\n"
        self.assertEqual(check_sync.md_step(md)["note"], "short note.")

    def test_match_passes(self):
        self.assertEqual(run(repo())[0], 0)

    def test_mismatch_names_step(self):
        code, out = run(repo(files={"00-screen.md": MD0.replace("18 questions", "20 questions"), "01-write.md": MD1}))
        self.assertEqual(code, 1)
        self.assertIn("step 0: page and steps/00-screen.md differ (on the page)", out)

    def test_note_mismatch_fails(self):
        code, out = run(repo(files={"00-screen.md": MD0.replace("can miss", "always miss"), "01-write.md": MD1}))
        self.assertEqual(code, 1)
        self.assertIn("(as a woman)", out)

    def test_missing_step_file_fails(self):
        code, out = run(repo(files={"00-screen.md": MD0}))
        self.assertEqual(code, 1)
        self.assertIn("step 1: no steps/01-*.md", out)

    def test_two_files_for_one_step_fails(self):
        code, out = run(repo(files={"00-screen.md": MD0, "00-screen-v2.md": MD0, "01-write.md": MD1}))
        self.assertEqual(code, 1)
        self.assertIn("step 0: more than one steps/00-*.md", out)

    def test_section_without_main_block_names_step(self):
        page = PAGE.replace('<div class="main"><p class="k">Step 1</p><h2>Write it down</h2></div>',
                            '<p class="line">step 1: write it down.</p>')
        code, out = run(repo(page=page))
        self.assertEqual(code, 1)
        self.assertIn("step 1: no main block", out)

    def test_real_repo_in_sync(self):
        code, out = run(Path(__file__).resolve().parent.parent)
        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
