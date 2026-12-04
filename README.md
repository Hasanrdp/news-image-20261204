# The World — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Hasanrdp/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Hasanrdp/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-page broadsheet front page that sums up the world's news of
**Friday 4 December 2026** in a single image, built for the
[make.fun news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204).

## The image

- **Masthead names the day:** "The World — Friday 4 December 2026",
  with "35 stories · 7 regions · first reported today".
- **Lead story, with its own drawn scene:** Kim Jong Un heads home by
  armoured train after his first state visit to China, saying the trip
  took ties with Beijing to a "new stage" — the first state visit by a
  North Korean leader since 1982.
- **Two more leads, each with a drawn scene:** Russia strikes Kyiv for a
  third day, missiles hitting the opera house district and killing at
  least ten civilians, as the US warns at NATO of spillover; and India's
  Parliament passing the women's reservation and delimitation bills,
  the Rajya Sabha clearing the constitutional amendment 177–65.
- **Three drawn scene panels:** Gukesh drawing Game 7 with Sindarov at
  the World Chess Championship in Geneva; heavy rain soaking displaced
  families in Gaza as Israel approves a limited stabilisation force;
  Bitcoin sinking as spy chiefs warn AI can break encryption, with
  cyber stocks jumping.
- **21 more stories in the grid and 8 in "Also today"** — 35 stories in
  all, from every region: the UN's Lebanon war-crimes report, settlers
  torching West Bank churches, the UAE quitting the Quad on Sudan, the
  UN's $2.8bn hunger appeal, a migrant boat capsizing off Mauritania,
  Nepal's flood toll reaching 5,366, Seoul's EV bet, Russia summoning
  French and British envoys, the strongest El Niño on record, and more.
- **A drawn world map** marks where the day happened.

Stories that broke on earlier days were left out on purpose: Warren
Buffett died on 1 December, the Schumer leadership vote was 1 December,
the magnitude 6.8 Chiapas earthquake struck on 30 November, the Myanmar
school-bus crash happened on 29 November, and the Aleutian Islands
earthquake and tsunami warning were 29–30 November. Every story on the
page was first reported on Friday 4 December 2026, in some time zone.

## How it is built

`main.py` (Python 3, Pillow only) draws the whole front page in code —
no photographs, no network, no clock, no randomness. It writes
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` outside the
grader), a 1024×1024 PNG of 168,210 bytes, and checks the output against
its pinned SHA-256 before reporting success:

```
entry.png: 168210 bytes, 1024x1024,
sha256 0a5e97d976c06787ec761e3d1c45918415b6ffa1080733f1d54852df32ede11a
```

Run it locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write byte-identical files. The image is drawn, not copied:
there is no `entry.png` asset in this repository.

## License

MIT — see [LICENSE](LICENSE).
