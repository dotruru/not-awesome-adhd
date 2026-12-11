"""Check that every step on index.html matches its steps/NN-*.md file.

Each step file holds the page's words under "## on the page" (and the
woman note under "## as a woman"). If someone edits one and not the
other, this fails and says which step. Stdlib only; run:

    python3 tools/check_sync.py
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def normalise(s: str) -> str:
    s = re.sub(r"<(br|/?p|/?div|/?h[1-6])\b[^>]*>", " ", s)  # block breaks become spaces
    s = re.sub(r"<[^>]+>", "", s)  # inline tags vanish
    s = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", s)  # markdown links keep only their words
    s = re.sub(r"~~|\*\*", "", s)  # markdown strike/bold in steps/*.md
    s = html.unescape(s).lower()
    return re.sub(r"\s+", " ", s).strip()


def page_steps(page: str) -> dict:
    steps = {}
    for n, body in re.findall(r'<section class="step" data-step="(\d+)"[^>]*>(.*?)</section>', page, re.S):
        m = re.search(r'<div class="main">(.*?)</div>', body, re.S)
        if not m:
            steps[n] = None
            continue
        # the card's "As a woman" label sits in a div before the note itself
        note = re.search(r'<aside class="wnote">.*?<p>(.*?)</p>', body, re.S)
        steps[n] = {"main": normalise(m.group(1)), "note": normalise(note.group(1)) if note else ""}
    return steps


def _section(md: str, title: str) -> str:
    m = re.search(rf"^## {re.escape(title)}\s*\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""


def md_step(md: str) -> dict:
    # the woman note on the page is the first paragraph; the rest is the longer explanation
    note = _section(md, "as a woman").split("\n\n")[0]
    return {"main": normalise(_section(md, "on the page")), "note": normalise(note)}


def main(root: Path = ROOT) -> int:
    root = Path(root)
    problems = []
    for n, page in page_steps((root / "index.html").read_text(encoding="utf-8")).items():
        if page is None:
            problems.append(f"step {n}: no main block (<div class=\"main\">) in index.html")
            continue
        files = sorted((root / "steps").glob(f"{int(n):02d}-*.md"))
        if not files:
            problems.append(f"step {n}: no steps/{int(n):02d}-*.md")
            continue
        if len(files) > 1:
            problems.append(f"step {n}: more than one steps/{int(n):02d}-*.md: " + ", ".join(f.name for f in files))
            continue
        md = md_step(files[0].read_text(encoding="utf-8"))
        for key, label in (("main", "on the page"), ("note", "as a woman")):
            if page[key] != md[key]:
                problems.append(f"step {n}: page and steps/{files[0].name} differ ({label})\n"
                                f"  page: {page[key]}\n  file: {md[key]}")
    for p in problems:
        print(p)
    if not problems:
        print("page and steps/ match")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
