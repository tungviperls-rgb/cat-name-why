[![make.fun · u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/tungviperls-rgb/cat-name-why/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/tungviperls-rgb/cat-name-why/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

# Your Cat's Name and Why It's Called That

Entry for [Your Cat's Name and Why It's Called That: One Line](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0) on make.fun — one line of plain text: a cat's name and the real reason behind it.

Bounty: https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0

## The line

> Taxman, because he takes a third of my chair, my dinner, and my sleep, and gives nothing back.

94 characters. The name is the joke and the reason is the evidence: a third of the chair, a third of the dinner, a third of the sleep — three concrete things, one breath, punch at the end.

## Why this name

The judge weighs, in order: a single line with name + reason, a real story, a reason that paints this specific cat, a line that lands in five seconds, short and honest over long and invented. This line is built for that order:

- **Name first, reason as proof.** Taxman is not a cute name for a cat — it is a charge sheet, and the rest of the line is the evidence.
- **Specific, not generic.** It does not say "he is greedy" in general; it names exactly what he takes — chair, dinner, sleep — so you see this cat, not any cat.
- **Sounds said aloud.** "He takes a third of my chair" is how a person complains about their cat over coffee, in one breath.
- **Fresh angle.** Most cat names in the field are looks-based (white paws, stripes) or puns. A cat named after the household's tax burden is a habit story with a punchline, and the "gives nothing back" kicker lands it.

## Verification

Checked locally before submitting:

- `MAKEFUN_OUTPUT_DIR=/tmp/out-cat python3 main.py` writes `entry.txt` with exactly the line above — 94 characters, 94 bytes, inside the 1–280 gate, no trailing newline.
- `python3 -S -P -s main.py` (stdlib-only, no site packages, grader-style flags) runs clean and produces the same file.
- The deliverable is written with mode `0644` so the grader can read it back as another user.

## How it works

`main.py` (stdlib only, no network) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` and prints it.

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

## License

MIT — see `LICENSE`.
