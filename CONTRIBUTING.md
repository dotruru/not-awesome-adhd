# fixing things

Nothing needs installing. You can do all of this in the GitHub website.

## a number or rule is wrong or out of date
The easy way is to open a ["something's wrong" issue](../../issues/new?template=number-is-wrong.yml) with a link to where it says so.

To fix it yourself:
1. Change the line in **`index.html`** (the page).
2. Change the same words in **`steps/NN-*.md`**, under `## on the page`. If it's a women's note, change the first paragraph under `## as a woman`.
3. Update the source in that step file: the link, the **exact quote** that backs up the new line, and the "Checked" date.
4. Open a pull request.

A check runs on every pull request. If the page and the step file don't say the same thing, it fails and tells you which step to fix. To run it yourself: `python3 tools/check_sync.py`.

## the rule for sources
Every factual line needs a source you have actually opened, plus the sentence from it that backs the line up. A link that's only on the right topic isn't enough. If the source only partly supports a line, soften the line ("some", "may", "if") until it matches. Don't add a disclaimer instead.

## your own experience
Use the ["add my experience" form](../../issues/new?template=add-my-experience.yml). Issues are public, so leave out names, places, and anything that could identify you. Experiences are read, and if one ends up on the page it's paraphrased. You're only credited if you ask to be.

## things this won't do
- Give doses or tell anyone what medication to take.
- Say "many" or "most" when the source says "several".
- Use tracking, cookies, or anything that loads from another site.
