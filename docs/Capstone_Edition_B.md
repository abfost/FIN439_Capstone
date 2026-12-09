# FIN 439 Capstone | Research Evolution

**Aly Foster · Amazon and Meridian · Historical simulation as of September 1, 2026**

## Edition A status

I could not verify an original Capstone Edition A or its submission receipt while preparing this draft. The table records the final analysis and its evidence. The Edition A entries and claims about what changed remain open pending the original submission.

## Edition B | Current decision

I would advise the Meridian investment committee to **defer the proposed 1% direct Amazon position** and **revise the system before using it to make investment decisions**. The historical reference price of $254.92 is above my $83.84 entry threshold. If the price fell to my $76.16 bear value, the direct position would cost about 0.70% of the portfolio, above the 0.50% limit. The base DCF is $104.81, and the illustrative bull case is $116.56.

| Item | Edition A | Edition B | Basis and evidence |
|---|---|---|---|
| Thesis and recommendation | Original pending | Defer at $254.92. At a hypothetical $80, advance to portfolio review. | In the precommitted price test, the 1% position stayed fixed. Direct downside fell from 0.70% to 0.048%, and both screens went from fail to pass. See [price validation](amzn-price-validation.md). |
| Data and sources | Original pending | Align 60 month-end AMZN closes with the ETF data from September 2021 through August 2026. Use a dated VT holdings snapshot to estimate indirect exposure. | Historical funding comparison and sourced prices. The VT snapshot is dated April 30, 2026 and was filed June 26. See [funding validation](funding-validation.md). |
| Assumptions and model design | Original pending | Compare funding the same 1% position by selling SGOV or VT. Keep the direct-position loss check separate from the look-through stress estimate. | Selling SGOV produced 6.86% historical annualized return and 5.53% volatility. Selling VT produced 6.78% and 5.38% and preserved the 65% reserve. Both failed the direct loss limit at the historical price. |
| Risk and uncertainty | Original pending | Treat the DCF as sensitive to long-run assumptions and qualify the AI recommendation about AWS spending. | Discounted terminal value accounts for 83.2% of base enterprise value. At 10.53% WACC, 2% to 4% terminal growth gives $93.77 to $119.21 per share. The [filing review](filing-review-validation.md) explains why consolidated CapEx is the first check. |

## What the final evidence changed or clarified

The funding comparison showed me that choosing what to sell matters even when the direct Amazon purchase stays at 1%. Selling VT leaves more in reserve and results in a smaller increase in volatility than selling SGOV in this sample. Neither choice fixes the valuation or direct-position loss issue at the historical price. The $80 test also gave the committee a concrete example of when the system would advance a trade for further review.

The Studio response identified a plausible risk that infrastructure spending could pressure free cash flow. I qualified the suggested AWS-only verification because the filing discusses company-wide cash CapEx and identifies both AWS infrastructure and fulfillment as drivers. My first check would be to compare consolidated cash CapEx as a share of revenue with the forecast. An AWS-only test would require a separately sourced spending series. I used the manual Purdue GenAI Studio workflow to test the app. See the filing-review validation for the original response and the checks I ran.

The bridge is provisional. Including the current portion of long-term debt by itself moved the base value to $104.50 in a separate reconciliation. Lease treatment still needs to be checked against the forecast. The portfolio comparison is historical, uses fixed weights, and excludes trading costs.
