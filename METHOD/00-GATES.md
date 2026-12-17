# The gates

Every idea at Naut Labs goes through the same gates, in this order. It has to pass all of them. Most ideas die at the first or the second.

The rule and the test are written down **before** any result is seen (that is the SPEC.md in each idea folder). Nothing is changed after.

| # | gate | the question | how |
|---|---|---|---|
| 1 | **Costs** | Is anything left after commission and slippage? | Every trade pays commission and at least one tick of slippage on entry and exit. A result before costs is not a result. |
| 2 | **Random entry** | Do random entries with the same exits do as well? | Same market, same period, same stop, target, time exit and costs; entries at random; thousands of runs. The idea must beat the random runs, not zero. For level ideas, the control is a mirror price at the same distance on the other side. |
| 3 | **The search** | You tried many settings and kept the best. Does it survive that? | Count every setting and variant tried. Correct for it (Bonferroni, or a stricter family-wise bar). A p-value of 0.01 after 100 tries is noise. |
| 4 | **Both halves** | Does it work in the first half of the data and in the second? | Split the period in two (and by market era). An edge that lives in one half only is a story about that half. |
| 5 | **Unseen data** | Does it hold on a period it was never fitted on? | A final stretch of data is kept closed until the rule is frozen. It is opened once. |
| 6 | **Neighbours** | Do the settings next to the chosen ones also work? | Move every setting a step each way. A real effect is a plateau; a fitted one is a spike. |
| 7 | **One trade** | Does the result depend on a handful of days? | Remove the best trades or best days. If the result vanishes, it was luck that happened once. |
| 8 | **Drawdown path** | Are the losses bunched more than chance would bunch them? | Shuffle the trade order many times and compare the worst drawdown. |

Gates 2, 3 and 8 are in [nulltest](https://github.com/nautlabsio/nulltest), one Python file, standard library only.

**CANNOT TELL is not a pass.** If a gate could not be run (no random-entry runs, the number of settings tried unknown), the idea has not passed it.

Every number that comes out of these gates is a hypothetical backtest, stated with its period and its costs. Nothing here is investment advice.
