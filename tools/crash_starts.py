"""crash_starts.py - SHIP-RUIN-GATE (row t_26120316371103564b): the FIXED crash-adjacent account starts.

The set is derived ONCE from the candle store and frozen here; it is never fitted per candidate:
each coin's 8 worst daily closes since 2024-06 by return, plus the market-wide 2025-10-10 and 2026-02-05.
The starts are 21 and 7 days before each crash day - the account lives the weeks before the crash, which is
what the fresh gate's starts never covered (NEAR26mSWPW's fresh gate started after 10-10).

Per coin, the worst daily closes (2024-06-01..2026-12-03, UTC daily close, worst return first):
  xrp   2026-02-05 -19.67%, 2025-03-03 -18.79%, 2025-10-10 -15.41%, 2024-12-09 -14.95%,
        2025-02-24 -11.57%, 2025-04-06 -10.37%, 2025-02-02 -10.35%, 2025-07-23 -10.33%
  ada   2025-03-03 -24.42%, 2025-10-10 -22.07%, 2024-12-09 -15.93%, 2026-02-05 -14.28%,
        2026-06-05 -12.85%, 2025-04-06 -12.37%, 2026-11-14 -12.34%, 2025-02-24 -11.45%
  doge  2025-10-10 -22.13%, 2025-03-03 -16.79%, 2026-02-05 -14.77%, 2025-02-24 -13.35%,
        2025-02-02 -12.94%, 2025-03-09 -12.61%, 2024-12-19 -12.26%, 2025-04-06 -11.66%
  near  2026-06-04 -21.90%, 2025-10-10 -17.29%, 2024-12-09 -16.88%, 2025-03-03 -16.38%,
        2026-10-08 -16.33%, 2026-02-05 -15.86%, 2024-08-05 -14.71%, 2026-10-29 -14.26%
  ena   2025-03-03 -23.43%, 2025-10-10 -20.31%, 2025-05-30 -19.35%, 2026-10-29 -16.31%,
        2026-06-04 -15.62%, 2025-10-11 -15.25%, 2025-02-24 -15.12%, 2026-02-05 -14.72%
"""
import datetime as dt

COINS = ('xrp', 'ada', 'doge', 'near', 'ena')
MARKET_DAYS = ('2025-10-10', '2026-02-05')
CRASH_DAYS = (
    '2024-08-05', '2024-12-09', '2024-12-19', '2025-02-02', '2025-02-24', '2025-03-03',
    '2025-03-09', '2025-04-06', '2025-05-30', '2025-07-23', '2025-10-10', '2025-10-11',
    '2026-02-05', '2026-06-04', '2026-06-05', '2026-10-08', '2026-10-29', '2026-11-14',
)
LEAD_DAYS = (21, 7)


def starts(days=CRASH_DAYS, lead=LEAD_DAYS):
    """the sorted unique account starts: each crash day minus each lead (21 and 7 days)"""
    out = set()
    for d in days:
        day = dt.date.fromisoformat(d)
        for n in lead:
            out.add((day - dt.timedelta(days=int(n))).isoformat())
    return tuple(sorted(out))


MARKET_STARTS = starts(MARKET_DAYS)          # the 4 starts the engine's 4-start scan used


def day_of(start, offset):
    """the UTC day of a curve point: the start plus its day offset (the score's curve is in days)"""
    return (dt.date.fromisoformat(str(start)[:10]) + dt.timedelta(days=int(offset))).isoformat()
