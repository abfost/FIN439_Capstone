# Post-trade funding comparison

The dashboard matches 60 monthly AMZN closes with the bundled ETF observations from September 2021 through August 2026. It derives 59 simple monthly returns, assumes fixed target weights and excludes trading costs. Annualized return is 12 times the monthly arithmetic average. Annualized volatility uses the covariance of monthly returns scaled by 12. The result is historical and the 6.50% threshold is applied as a historical proxy for the mandate.

AMZN uses month-end closing prices, with pre-split months quoted on a comparable split-adjusted scale. Sources by span:

- September–December 2021: https://www.statmuse.com/money/ask?q=amazon+monthly+stock+price+years+2020-2021
- January 2022–December 2023: https://www.statmuse.com/money/ask?q=amazon+stock+price+by+months+2022-2023
- January–August 2024: https://deltascreener.com/stock/AMZN/history
- September 2024–August 2026: https://www.statmuse.com/money/ask/amazon-last-5-years

At the 1% direct position, the current portfolio returned 6.75% annualized with 5.32% volatility. Funding from SGOV produced 6.86% and 5.53%. Funding from VT produced 6.78% and 5.38%. Both funded trades still failed the original direct-position downside limit. A zero-weight control reproduced the same return and volatility across all three rows.
