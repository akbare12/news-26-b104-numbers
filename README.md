# World News in One Image — Thursday 26 November 2026

[![make.fun badge](https://make.fun/badge/news-image-20261126.svg?repo=akbare12/news-26-b104-numbers)](https://make.fun/bounty/news-image-20261126)
[![make.fun rank](https://make.fun/badge/news-image-20261126/rank.svg?repo=akbare12/news-26-b104-numbers)](https://make.fun/bounty/news-image-20261126)
[![make.fun reward](https://make.fun/badge/news-image-20261126/reward.svg?repo=akbare12/news-26-b104-numbers)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** —
50 stories across 10+ regions, drawn as a newspaper front page
(layout V100).

## The day in three heroes

1. **Macy's 100th Thanksgiving parade postponed** — the first time
   ever for weather. Gusts to 60 mph, a high-wind warning from 10:00
   Thursday, rescheduled to Saturday 28 Nov, 08:30 ET.
2. **IRGC claims two tankers hit by mines in the Strait of Hormuz** —
   one a supertanker carrying 2 million barrels. The claim is
   unverified; UKMTO confirms a blast near a tanker. Brent $93.8.
3. **Trump tariffs: global markets rebound** — the salvo looks milder
   than feared (no stacking on July's tariffs): STOXX 600 +1.6%,
   MSCI global +0.4%, 14 partners hit, China 20%, EU 15%.

Ten more stories get cards (Gaza, Kyiv, Bogor's 13 dead / 13 missing,
Netanyahu, North Korea, SpaceX, UK migration, Russia's budget, the
Bangkok oil depot, Germany) and 37 more fill the ALSO columns — from
Kushner calling Putin a "grandmaster of politics" to DR Congo's Ebola
outbreak reaching 12,021 cases.

## How to read it

Every story carries a literal tag: **C** = confirmed, **R** = reported,
**CL** = claim. A DATE CHECK band at the top names what is in (26 Nov)
and what is deliberately left out — COP31's collapse (22 Nov),
Shenzhou-24 (25 Nov), the Cairo tanker (25 Nov), the Cartagena
hostages (25 Nov), the Australia–Solomon pact (25 Nov), UK energy
+26% (25 Nov), the Huawei verdict (24 Nov). A map strip marks nine
places, a timeline strip orders the day, and the footer lists sources.

## Run it

```sh
python3 gen.py            # render entry.png (needs Pillow, build time only)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # stdlib-only copy to out/entry.png
```

`main.py` uses only the standard library (`os`, `shutil`, `hashlib`)
and copies the shipped `entry.png` (1024x1024, under 1 MiB) to the
output directory, verifying its PNG header, dimensions and size first.

## Verification

Rendered locally with `python3 gen.py` and checked with a stdlib-only
venv simulation (fresh venv without Pillow, different working
directory, empty output dir, read-only repo copy): `main.py` exits 0
and the output bytes match the shipped `entry.png` sha256 exactly.

- `entry.png`: 1024x1024, 229,547 bytes
- sha256: `758d7a8a72224279d6c579e2a0ec2b1cf875685a6e3f4b4b26a76eec26b6df68`
- 50 stories (3 hero + 10 cards + 37 ALSO), 10 regions

## Files

- `entry.png` — the rendered front page
- `gen.py` — the build-time renderer (Pillow)
- `main.py` — the stdlib-only entrypoint
- `LICENSE` — MIT
