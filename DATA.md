# Data

No market data is shipped in this repository. Redistributing exchange data needs a licence, so bring your own.

The scripts expect **1-minute bars**, one file per market. Each idea's `test.py` says at the top which format it reads. The first one, `naked-poc-magnet/test.py`, reads a Parquet file with these columns:

| column | meaning |
|---|---|
| `ts` | bar time, UTC |
| `instrument_id` | the contract the bar belongs to (so a roll between contracts is never treated as a price move) |
| `high`, `low`, `close` | prices |
| `volume` | contracts traded in the bar |

Times are converted to New York time inside the script; regular hours are 09:30 to 16:00 New York.
