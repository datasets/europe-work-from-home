Working from home in the EU has shifted from full-time to part-time since the pandemic. In 2025, 9% of employed people usually worked from home, down from 13% at the peak in 2021 but still well above 5% in 2019; another 14% did so sometimes, up from 9% in 2019. Almost one worker in four now works from home at least some of the time. This dataset gives the share of employed people aged 15 to 64 who work from home usually, sometimes or never, in every EU country and several neighbours since 1992, from Eurostat's Labour Force Survey.

## What stands out

- **The Netherlands leads by far**: 52% of Dutch workers worked from home at least sometimes in 2025; among EU countries Sweden (45%), Luxembourg (43%) and Finland (42%) come next.
- **In Romania and Bulgaria hardly anyone does**: 4% or less worked from home even occasionally. In Italy it was 8%, against 36% in France and 25% in Germany.
- **Finland and Ireland have the most full-time home workers**, with about one worker in five usually working from home.

## Data

- `data/work-from-home.csv`: one row per country per year: the share of employed people aged 15 to 64 who usually, sometimes and never work from home, the share who usually do for women and men, and Eurostat's notes on breaks in the series and less reliable figures. It covers the EU, the euro area, the 27 member states, and Iceland, Norway, Switzerland, the United Kingdom (to 2019), Türkiye and Western Balkan countries where Eurostat has figures.

The figures come from the EU Labour Force Survey, which asks people in work how often they worked at home in the previous four weeks. A new EU survey law in 2021 changed the questions, breaking the series that year, so figures from 2021 on are not fully comparable with earlier years, including the comparisons with 2019 above; other breaks in some countries and years are marked in the notes column.

## Source and licence

Eurostat, [Employed persons working from home as a percentage of the total employment (lfsa_ehomp)](https://ec.europa.eu/eurostat/databrowser/view/lfsa_ehomp/default/table), via the Eurostat dissemination API. Eurostat data may be reused free of charge with acknowledgement of the source, under CC BY 4.0 ([copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice)); this package is also CC BY 4.0. Please credit Eurostat.

## Upkeep

Updated annually. A GitHub Actions job checks Eurostat monthly, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. Eurostat adds each year's figures in spring and sometimes revises earlier years.
