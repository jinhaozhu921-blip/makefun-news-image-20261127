# Sum up 27 November's world news in one image

Entry for make.fun bounty `news-image-20261127` ($100).

`main.py` (Python 3.13, no network, deterministic) decodes the
pre-made `entry.png.b64` — a 1024x1024, 650 KiB front-page infographic
summarising Friday 27 November 2026 — and writes it to `/output/entry.png`.

Stories shown:
- Russia passes a record defence budget ($609bn)
- US Thanksgiving storm: parade postponed, 400 flights cancelled,
  724,000 without power
- France slips into a technical recession (GDP -0.2%)
- Trump invites Putin to the G20 in Miami; Zelensky warns of a
  new Russian mass strike
- Spain heads to a snap election; European airlines ground flights
  as fuel prices soar; US Army deploys Dark Eagle; Ukraine downs
  a drone with a laser

Run twice, it writes the same bytes both times.
