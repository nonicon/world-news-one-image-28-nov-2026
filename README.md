# World News in One Image — 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/nonicon/world-news-one-image-28-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/nonicon/world-news-one-image-28-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page newspaper front page summing up the world news of
**Saturday, 28 November 2026**. The image is the entry: `main.py`
copies the pre-rendered `entry.png` to the output directory.

## What the image shows

- **Lead story — Afghanistan:** an explosion at a mining explosives
  depot beside a middle school in Asadabad, Kunar, kills seven
  students and injures up to 99 people; officials blame negligence
  at the depot.
- **War in Ukraine:** Russia says it shot down 1,246 Ukrainian
  drones overnight; Kyiv offers a Black Sea ceasefire so grain
  ships can sail.
- **Politics / Australia:** Victoria turns Liberal after 12 years of
  Labor; Jess Wilson is set to become the state's first popularly
  elected female premier.
- **Politics / Taiwan:** voters pick mayors and vote on nuclear
  power as 33 Chinese warplanes circle the island.
- **Aid / Gaza:** an Israeli strike kills two Doctors Without Borders
  staff in Gaza City; the army acknowledges the strike.
- **Economy / Germany:** the Bundestag passes a record €556bn budget
  for 2027, with €210bn of new borrowing and €12bn of aid for
  Ukraine.
- **Justice / Kenya:** doomsday cult leader Paul Mackenzie is
  convicted of the manslaughter of 123 followers in Shakahola forest.
- **Also today (ticker):** a Peruvian army helicopter crash kills
  eight; Uganda begins Africa's first mRNA Ebola vaccine trial;
  Spain votes Sunday in a snap election; the US disables a ship it
  says breached the Iran blockade; a Houthi missile is brought down
  over Riyadh; the S&P 500 rises 1.6%.

Every story was checked against news reported on 28 November 2026
before the image was drawn. Events from other dates were left out.

## How the image was made

`render.py` paints the front page from scratch with Pillow: masthead
and date line, a flat-illustration lead panel (schoolhouse, mountains
and a smoke plume over Kunar), six story cards with small pictogram
panels, and a news ticker. All text is set in DejaVu fonts. No
photographs or artwork from any other source are used.

## Running it

```sh
python3 render.py          # rebuild entry.png from the drawing code
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`main.py` uses only the Python standard library, needs no network,
and writes identical bytes on every run. The output is a 1024×1024
PNG, well under the 1 MiB limit.

## Licence

MIT — see `LICENSE`.
