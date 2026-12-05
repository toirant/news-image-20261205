# news-image-20261205 — The World in One Page

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/toirant/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/toirant/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261205)
**"Sum up 5 December's world news in one image"** ($100 pot, top 50 share;
1st $20). Deadline: 7 December 2026, 00:00 UTC.

## The image

A newspaper front page — **"THE WORLD IN ONE PAGE — SATURDAY, 5 DECEMBER
2026"** — drawn in code by `draw_poster.py` from the news first reported
on 5 December 2026 (checked against live wires the morning of the build):

- **Lead — Indonesia:** at least 62 killed as unrest sweeps Papua.
- **Russia:** blast at the Sarov nuclear research centre kills five.
- **Ukraine:** Russian strikes on Kyiv kill 25; the German embassy damaged.
- **World economy:** Christine Lagarde elected chair of the World Economic
  Forum.
- **United States:** former Trump adviser John Bolton jailed for six months.
- **Also today:** India's central bank lifts its rate to 6%; Kim Jong Un
  returns home after his China visit; Bitcoin slides ~14%; Ebola cases
  pass 12,500.

## How it works

`main.py` (Python 3, standard library only) copies the poster
`entry.png` (1024×1024, 135,853 bytes) to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), checks it against
the gate limits (≤ 1 MiB, ≤ 1024×1024), and verifies the copy is
byte-identical to the shipped file, so both grader runs write the same
bytes. No network, no randomness, no clock.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`draw_poster.py` is the generator that drew the poster (Pillow + the
system Liberation fonts); it is kept in the repo so the image's origin
is auditable, but the entrypoint does not run it.
