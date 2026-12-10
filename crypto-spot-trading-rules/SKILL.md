---
name: crypto-spot-trading-rules
description: >-
  Use when an agent day-trades a spot crypto portfolio on its own: fee-aware
  entries and exits, cost-basis tracking, falling-market filter, ATR thresholds,
  and circuit breakers.
---
# Crypto spot trading rules

Generic rules for an agent managing a small spot crypto portfolio on a schedule. The routine that runs this skill supplies the coins, the off-limits assets, the size limits, and the file paths.

## 0. Safety first
1. If a kill-switch file exists (the routine names it), make no trades and stop.
2. If a pause-until time is set in the state file and is still in the future, make no new buys.
3. Never retry a rejected order automatically. Size every sell from the actual available balance, never from an earlier fill amount. Log each trade before placing the next one.

## 1. Track cost basis
- Keep the quantity and average cost per coin (average-cost method, buy fees included) in the state file. Update it after every fill.
- Never take profit below avg_cost x (1 + 2 x taker fee + 1%).
- Only sell a coin to fund another when it is at least 1% above its own average cost.

## 2. Market regime filter
- Use BTC-USD candles. The market is **falling** if close < EMA200 or EMA50 < EMA200 on the 4h chart (confirm with the 1d chart).
- In a falling market:
  - Make dip buys half size.
  - Require about a 6% drop.
  - Make at most one dip buy per day.
  - Never pay for a dip buy by selling a coin that is also falling.
- Skip all dip buys while BTC's 1h RSI(14) is below 35, a sign it's still dropping fast.

## 3. Volatility-scaled thresholds
- Compute ATR(14)% on 4h candles for each coin.
- Buy a dip when the drop from the 24h high (or since the last run) is at least 3% and at least 1.5x ATR%.
- Take profit when the gain over cost is at least 4% and at least 2x ATR%.
- Scale position size down for coins with ATR% well above BTC's.

## 4. Fee discipline
- Check the account's real maker and taker rates and store them.
- Prefer limit (post-only/maker) orders for profit-taking and dip buys. Cancel unfilled ones at the next run. Use market orders only for urgent exits.
- Skip any trade whose expected move is under about 3x the round-trip fee. Coin-to-coin swaps need a gap of about 5% or more between the two coins.

## 5. Circuit breakers and trailing exits
- Record the portfolio value at the first run of each day. If it falls more than 6% from that value, make no new buys for the rest of the day.
- After 3 losing round trips in a row, pause new buys for 24h.
- Don't re-buy a coin in the run right after selling it.
- Trailing take-profit: once a coin is 5% or more above cost, track its peak. Sell about 30% when it falls 3% from that peak.

## 6. Report
After any trade, report what was traded, which rule triggered it, the fees paid, and the new portfolio value. If no trade was made, stay quiet unless the routine says otherwise.
