# backtest-graveyard

A backtest is not an edge.

This repository holds trading ideas that looked good in a backtest and then died, each with the exact test that killed it, and the test method itself. Anyone may download an idea and try to make it work.

Nothing here is investment advice or a recommendation to buy or sell. Every result is a hypothetical backtest or a historical study, with its period and costs stated.

## Layout
- `METHOD/` — how ideas are tested: costs, the multiple-testing bar, random-entry and placebo controls, both halves of the data, an unseen period, neighbour settings.
- `IDEAS/<name>/` — one folder per dead idea: `SPEC.md` (the rule as written before the test), `RESULT.md` (numbers and the test that killed it), `test.py`, `KILL.json`.
- `KILLS.csv` — one line per idea.
- `DATA.md` — the 1-minute CSV format the scripts expect. No market data is included; bring your own.

## CFTC Rule 4.41
Hypothetical or simulated performance results have certain inherent limitations. Unlike an actual performance record, simulated results do not represent actual trading. Also, since the trades have not been executed, the results may have under- or over-compensated for the impact, if any, of certain market factors, such as lack of liquidity. Simulated trading programs in general are also subject to the fact that they are designed with the benefit of hindsight. No representation is being made that any account will or is likely to achieve profits or losses similar to those shown.

Naut Labs LLC · nautlabs.io
