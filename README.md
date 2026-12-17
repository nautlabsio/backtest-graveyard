<p align="center"><img src="assets/banner.png" alt="Backtest Graveyard" width="100%"></p>

<p align="center">
<a href="KILLS.csv"><img alt="dead ideas" src="https://img.shields.io/badge/dead%20ideas-1-13213F?style=flat-square"></a>
<a href="https://nautlabs.io"><img alt="nautlabs.io" src="https://img.shields.io/badge/nautlabs.io-E2B24C?style=flat-square"></a>
<a href="https://x.com/NautLabsiO"><img alt="@NautLabsiO" src="https://img.shields.io/badge/@NautLabsiO-000000?style=flat-square&logo=x"></a>
</p>

# Backtest Graveyard

**A backtest is not an edge.**

Every idea here looked good in a backtest. Every one of them died when it met a fair test: a random-entry control, the number of settings tried, data it had never seen. Each folder holds the whole idea (the rule as written before the test, the script, the result, and the test that killed it), so you can download it and try to make it work.

Nothing here is investment advice or a recommendation to buy or sell. Every result is a hypothetical backtest or a historical study, with its period and costs stated.

## The graveyard

| idea | market | period | killed by |
|---|---|---|---|
| [naked POC magnet](IDEAS/naked-poc-magnet) | ES NQ | 2015-01..2026-07 RTH | mirror-price control |

New ideas are added one at a time, each on the day it is posted on [@NautLabsiO](https://x.com/NautLabsiO).

## How to read a folder

```
IDEAS/<name>/
  SPEC.md     the rule and the test, written BEFORE the result
  RESULT.md   the numbers, and the test that killed it
  test.py     the script that produced them
  KILL.json   the kill record, one line
```

The SPEC is written first on purpose. If the rule or the test changes after the result is known, the test means nothing.

## Try to raise one from the dead

1. Bring your own 1-minute data ([DATA.md](DATA.md)). No market data is shipped here.
2. Run `test.py` and check you get the same numbers.
3. Change the idea. Then hold your version to the same gates ([METHOD](METHOD/00-GATES.md)): costs, random entry, the number of settings you tried, both halves of the data, an unseen period.
4. To check your own trade list against luck, use [nulltest](https://github.com/nautlabsio/nulltest). To see what random entries do on a TradingView chart, use [random-entry-benchmark](https://github.com/nautlabsio/random-entry-benchmark).

If you find something that survives all of it, we'd like to hear about it: [@NautLabsiO](https://x.com/NautLabsiO).

## Related

- [nulltest](https://github.com/nautlabsio/nulltest): does this backtest result beat luck?
- [random-entry-benchmark](https://github.com/nautlabsio/random-entry-benchmark): what luck alone does on a chart.
- [nautlabs.io](https://nautlabs.io): Naut Labs. [okoterminal.com](https://okoterminal.com): OKO, our trading terminal.

## CFTC Rule 4.41
Hypothetical or simulated performance results have certain inherent limitations. Unlike an actual performance record, simulated results do not represent actual trading. Also, since the trades have not been executed, the results may have under- or over-compensated for the impact, if any, of certain market factors, such as lack of liquidity. Simulated trading programs in general are also subject to the fact that they are designed with the benefit of hindsight. No representation is being made that any account will or is likely to achieve profits or losses similar to those shown.

Naut Labs LLC · [nautlabs.io](https://nautlabs.io)
