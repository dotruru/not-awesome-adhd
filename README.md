# not awesome adhd

A one-page guide that takes you from "I think I might have ADHD" to having meds, in England, step by step. There's a switch at the top called **read this as a woman**. Turning it on adds notes about what's different for women.

**The page:** https://dotruru.github.io/not-awesome-adhd/ (add `?as=woman` to the link to share it with the notes already on)

![the page](assets/og.png)

## Why this exists

GitHub has plenty of ADHD repos: focus apps, AI prompts that answer you in bullet points, and "awesome" lists of productivity tools. A GitHub search for "right to choose adhd", "adhd assessment uk", "adhd nhs" or "adhd diagnosis adult" finds nothing (checked December 2026). Nobody had written down the boring part, which is how you actually get assessed and treated. Almost nothing was written for women.

This repo covers that part, and it's honest about the bits that aren't awesome.

## What's in here

| | |
|---|---|
| [`index.html`](index.html) | the page: no build step, nothing loaded from other sites |
| [`steps/`](steps) | one file per step: the line from the page, a longer version, the note for women, and every source **with the exact quote** that backs it up |
| [`list.md`](list.md) | the places worth knowing about, each with a one-line note on what to use it for |
| [`sources/`](sources) | the fact-check records: every claim, its verdict, and what had to be rewritten |
| [`design.md`](design.md) | why the page looks the way it does, and the reading research behind it |
| [`assets/`](assets) | the pictures and fonts, and [where they came from](assets/CREDITS.md) |
| `wish-i-knew.md` | coming soon. It will be written from my own notes, not researched. |

## How it was checked

Every factual line on the page went through a fact-check before it shipped. A claim only passed if the source was opened and the line that backs it up was quoted. A real source that's merely on the right topic didn't count. On the first pass, 4 of 21 claims were overstated and were rewritten. One example: "many women say meds feel weaker before a period" became "some women", because the only study is 9 women. The records are in [`sources/`](sources).

Waits, prices and NHS rules change. Every step file says when it was last checked.

## Fix something

- **A number or a rule is wrong or out of date:** open a ["something's wrong" issue](../../issues/new?template=number-is-wrong.yml), or edit the step file and the page and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).
- **You want to share what happened to you:** use the ["add my experience" form](../../issues/new?template=add-my-experience.yml). Issues are public, so leave out anything that identifies you.

## Not medical advice

This is a map of the process, written by someone going through it. It isn't a diagnosis and it isn't advice about your treatment. Talk to your GP or prescriber about your own care.

## Licence

The writing is under [CC BY 4.0](LICENSE) and the code under [MIT](LICENSE-CODE). The pictures are public domain and the fonts are under the SIL Open Font License: see the [picture and font credits](assets/CREDITS.md). The look is inspired by *Return of the Obra Dinn*; none of the game's art is used.

- dotruru
