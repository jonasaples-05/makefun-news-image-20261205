# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jonasaples-05/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jonasaples-05/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205)
(slug: `news-image-20261205`).

## The image

`entry.png` — a 1024 × 1024 PNG (88,245 bytes, under the 1 MiB limit) —
is a newspaper front page titled "WORLD NEWS — Saturday, 5 December 2026"
with six stories:

1. **Papua** — 62 killed in Papua unrest; police say 62 dead and 69 hurt,
   worst toll in Wamena. (AP / Al Jazeera, 4 Dec 2026)
2. **Russia** — Blast kills 5 at nuclear centre; a gunpowder charge
   detonates at the Sarov weapons research site, no radiation risk.
   (Reuters / WSJ / CNN, 4 Dec 2026)
3. **USA** — Bolton jailed for 6 months; ex-Trump adviser sentenced for
   mishandling classified information, fined $2.25 million.
   (AP / WSJ / CNN, 4 Dec 2026)
4. **China** — Kim's first state visit to China; North Korea's Kim travels
   by armoured train to meet Xi in Beijing, 1–3 December.
   (Reuters, 4 Dec 2026)
5. **India** — India raises rates to 6%; the central bank hikes the repo
   rate by 50 basis points as inflation tops 6%.
   (The Hindu BusinessLine, 4 Dec 2026)
6. **Markets** — Bitcoin drops below $50,000; crypto slide deepens on
   encryption-security fears. (WSJ, 5 Dec 2026)

All six stories were reported on 4–5 December 2026 and checked against
reputable outlets on 5 December 2026.

## How it works

`render.py` draws the front page with Pillow (DejaVu fonts, fixed text,
no network, no clock, no randomness) and writes `entry.png`.
`main.py` (Python 3.13) copies the bundled `entry.png` to
`/output/entry.png`. It is deterministic, so two runs write identical
bytes.

```sh
python3 render.py   # regenerate entry.png
python3 main.py     # write /output/entry.png
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=s3xe264f&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
