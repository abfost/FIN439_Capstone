# Meridian Investment Committee | Amazon decision memo

**Aly Foster · FIN 439 Capstone · Historical simulation as of September 1, 2026**

ChatGPT assisted with implementation, validation, and drafting. Purdue GenAI Studio reviewed a public filing excerpt. I own the analysis and the decision. This project is for education and is not investment advice.

## Committee decision

Defer the proposed **1.00% direct Amazon position** at the model's **$254.92 historical reference price**. Keep the current allocation for this decision and return the analysis system for revision before relying on it for an investment decision.

## Why defer

The model estimates Amazon at **$76.16 to $116.56 per share**, with a **$104.81 base case**. The bear case cuts consolidated operating margin by 1 percentage point and raises CapEx as a share of revenue by 2 points. The illustrative bull case raises operating margin by 1 point. With the base case and a 20% margin of safety, the entry threshold is **$83.84**. A fall to the bear value would cost **0.70% of the portfolio** on the proposed direct position, above the **0.50%** limit.

| Funding choice at 1.00% direct AMZN | Historical annualized return | Annualized volatility | Treasury-bill reserve | Direct downside check |
|---|---:|---:|---:|---|
| Current portfolio | 6.75% | 5.32% | 65.00% | No direct position |
| Sell SGOV | 6.86% | 5.53% | 64.00% | Fail |
| Sell VT | 6.78% | 5.38% | 65.00% | Fail |

Both trades clear the 6.50% historical return hurdle and the 3.00% reserve minimum in this comparison. Selling VT preserves the reserve and produces less historical volatility than selling SGOV. It also removes some existing Amazon exposure through VT. The return and volatility estimates use 59 aligned monthly returns, fixed portfolio weights and no trading costs.

## When to revisit

Reopen the proposal if price reaches the applicable entry threshold and the 1% position also clears the direct loss limit under refreshed assumptions. In the documented $80 scenario, both screens passed and modeled direct loss fell to **0.048%**. That result advances the proposal to portfolio review. Before an allocation decision, update the source inputs, evaluate trading costs and concentration, and confirm the mandate checks with the chosen funding source.

Terminal value accounts for **83.2% of base enterprise value**. A separate current-debt adjustment lowered the base estimate to **$104.50**. Lease treatment and the provenance of the historical reference price still need reconciliation. Monitor cash CapEx relative to revenue and management commentary on AWS infrastructure and fulfillment before revising the forecast.

## Validation and AI use

See the [price test](amzn-price-validation.md), [funding calculation and data sources](funding-validation.md), [clean run](clean-run.md), and [Purdue GenAI Studio review](filing-review-validation.md). The manual AI review flagged a cash CapEx uncertainty. I qualified its AWS-specific verification suggestion because the cited excerpt describes consolidated spending.
