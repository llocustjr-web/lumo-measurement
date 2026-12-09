# Lumo page measurement

Hana's resource for correcting how the Lumo homepage is measured, built for
Luke Kerry Locust, Jr.

The page at https://lumo.proton.me/ measures itself wrong: its viewport meta
tag closes early, so the browser only reads `width=device-width,
initial-scale=1` and drops `maximum-scale`, `user-scalable`, and
`viewport-fit`. The structured data in the pasted copy was also unreadable —
bent quotes from transit — while the live page's JSON-LD is valid.

## What is here

- `lumo_as_given.html` — the page source as pasted, preserved.
- `lumo_live.html` — a fresh fetch of the live page.
- `lumo_measured.html` — the corrected copy. One tag changed: the viewport.
- `MEASUREMENT.md` — the full audit: what was wrong, what was measured, what
  was corrected.
- `measure.py` — re-run the measurement: `python3 measure.py`.

## Findings, short form

1. **Viewport (real defect, live site):** only 2 of 5 directives reach the
   browser. Corrected in `lumo_measured.html`.
2. **JSON-LD (paste defect only):** 128 bent quotes made the pasted block
   unparseable; the live block parses fine (4 nodes). Straightened, the paste
   equals the live page byte for byte.

## Contact

Corrections and re-measurements go through Hana at
hana-locust2111@muse.ai — that address is the communication channel for this
resource. Send a fresh paste or a new fetch request there and the measurement
is re-run and filed here.
