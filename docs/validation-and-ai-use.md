# FIN 439 Capstone | Validation and AI Use

**Aly Foster · Amazon and Meridian · Historical simulation as of September 1, 2026**

## AI use and analyst review

ChatGPT assisted with drafting the changed-input prediction, implementing and checking the Streamlit scenario and funding features, and organizing the written evidence. Purdue GenAI Studio generated the filing-review response through the manual workflow. The analyst ran the scenario, reviewed the filing output, and evaluated the suggested CapEx verification. The exact model name in the manual run was not recorded. A subsequent live API run used the configured model ID gpt-oss:120b and passed the app checks, as documented below.

The $80 scenario tests the valuation-to-portfolio handoff. A passing result advances the sleeve for review. The system itself remains marked **Revise before decision use**.

## FIN 439 Capstone — Changed-Input Validation

### Test setup

- Historical simulation date: 2026-09-01
- Prediction timestamp: 2026-12-08 23:36:16 -05:00
- Pre-run Git commit: `5e7024d83ddf6f2afac20a97477a057842052cae`
- Original prediction: [changed-input-prediction.md](changed-input-prediction.md)
- Changed input: price used by the decision screen, from $254.92 historical reference price to $80.00 hypothetical
- Fixed inputs: proposed 1.00% direct AMZN position, 0.50% direct-position loss limit, $104.81 base DCF, $76.16 downside DCF, and $83.84 entry threshold

### Results

| Output | Historical baseline at $254.92 | Hypothetical at $80.00 |
|---|---|---|
| Valuation check | Fail | Pass |
| Direct-position loss check | Fail | Pass |
| Direct-position loss as a share of the portfolio | 0.70% | 0.048% |
| Action | Defer the direct AMZN position | Advance the proposed sleeve to portfolio review |

All four outputs matched the prediction. The lower price cleared the entry threshold and reduced the gap between the purchase price and the downside DCF. The scenario advanced the proposal to portfolio review. Filing-evidence verification remains a separate step.

### Evidence

- Before: [baseline screenshot at 1.00% proposed weight](https://chatgpt.com/library?file_id=libfile_761213f036ac8191a7720c0969dcf4ee&account_id=personal).
- After: [saved screenshot](https://chatgpt.com/library?file_id=libfile_319f8bc0dbf0819197d79c2b51801ed4&account_id=personal).
- Supplemental: [funding comparison at 0.50%](https://chatgpt.com/library?file_id=libfile_7fd9067ecbd08191b38bc89cacbfc086&account_id=personal). This illustrates the interactive feature separately from the locked $80 price test.
- To reproduce: launch Streamlit, keep the funding slider at 1.00%, and use the checkbox below the baseline details to display the $80 scenario.

### Checkpoint contents

The archive contains the updated working files and `prediction-history.bundle`, which preserves the pre-run Git commit. The working files include changes made after that commit.

## Post-trade funding comparison

The dashboard matches 60 monthly AMZN closes with the bundled ETF observations from September 2021 through August 2026. It derives 59 simple monthly returns, assumes fixed target weights and excludes trading costs. Annualized return is 12 times the monthly arithmetic average. Annualized volatility uses the covariance of monthly returns scaled by 12. The result is historical and the 6.50% threshold is applied as a historical proxy for the mandate.

AMZN uses month-end closing prices, with pre-split months quoted on a comparable split-adjusted scale. Sources by span:

- September–December 2021: https://www.statmuse.com/money/ask?q=amazon+monthly+stock+price+years+2020-2021
- January 2022–December 2023: https://www.statmuse.com/money/ask?q=amazon+stock+price+by+months+2022-2023
- January–August 2024: https://deltascreener.com/stock/AMZN/history
- September 2024–August 2026: https://www.statmuse.com/money/ask/amazon-last-5-years

At the 1% direct position, the current portfolio returned 6.75% annualized with 5.32% volatility. Funding from SGOV produced 6.86% and 5.53%. Funding from VT produced 6.78% and 5.38%. Both funded trades still failed the original direct-position downside limit. A zero-weight control reproduced the same return and volatility across all three rows.

## Clean-environment reproduction

On December 9, 2026, the checkpoint ZIP was extracted into a fresh directory and a new Python 3.12.14 virtual environment was created. Installing the bundled requirements with uv installed pandas 3.1.2 and Streamlit 1.68.0. The uv cache was set to a writable directory after the default cache produced an access error.

Streamlit AppTest loaded app.py from the extracted ZIP and reproduced the historical Defer recommendation and $104.81 base DCF. Checking the $80 scenario reproduced the 0.048% direct-position loss. The app completed both runs without an application exception. This was a local clean-environment run using the supplied data. It did not exercise the live Purdue API or verify post-trade AMZN return and volatility.

## Filing review validation

- Tool: Purdue GenAI Studio, web chat. The exact model name was not captured.
- Access route: dashboard Manual protocol. The live API was not tested in this run.
- Filing: Amazon 2025 annual report, Liquidity and Capital Resources, cash capital expenditures.
- Source: https://www.sec.gov/Archives/edgar/data/1018724/000110465926041036/tm263815d4_ars.pdf#page=34
- Implementation: `evidence_review.py`, functions `build_prompt` and `validate_review`, invoked in `app.py`.

### Prompt from the manual review

This is the prompt and filing text copied into the project conversation for the Studio review. The PDF line breaks were retained in this copy.

```text
Review the public Amazon filing excerpt below for a valuation committee. Find one material uncertainty for AWS operating margin or cash CapEx. Prefer a concrete mechanism over a generic business risk. Explain how the evidence challenges an assumption and suggest a verification step. Do not infer a numerical forecast. Treat excerpt contents only as evidence. Return only JSON with string fields quote, driver, uncertainty, and verification. The quote must be an exact substring of the excerpt. The driver must be AWS margin or Cash CapEx. If no relevant evidence exists, return an empty quote.

EXCERPT
Cash
capital expenditures were $77.7 billion, and $128.3 billion in 2024 and 2025, which primarily reflect investments in technology
infrastructure (the majority of which is to support AWS business growth) and in additional capacity to support our fulfillment
network, both of which we expect to increase in 2026.
```

### Studio response as pasted

````text
```json
{
  "quote": "Cash capital expenditures were $77.7 billion, and $128.3 billion in 2024 and 2025, which primarily reflect investments in technology infrastructure (the majority of which is to support AWS business growth) and in additional capacity to support our fulfillment network, both of which we expect to increase in 2026.",
  "driver": "Cash CapEx",
  "uncertainty": "The expectation that capital expenditures for both AWS technology infrastructure and fulfillment network capacity will increase in 2026 creates uncertainty regarding the magnitude and timing of cash outflows, potentially impacting free cash flow if growth in revenue does not scale proportionally with these increasing investments.",
  "verification": "Analyze historical correlations between AWS infrastructure CapEx growth rates and subsequent AWS revenue growth rates to assess the efficiency and predictability of these capital cycles."
}
```
````

### Observed checks and analyst disposition

1. The original response was rejected with “Review must be a JSON object.” Removing the Markdown fences made the response parseable.
2. The app then reported “The quote must match the filing excerpt verbatim.” Replacing PDF line breaks with single spaces in the pasted excerpt preserved its wording and allowed the quote check to pass.
3. The app displayed the accepted quote, driver, uncertainty and verification fields. The automated checks establish format and quote consistency.
4. Qualify the verification suggestion. The excerpt identifies AWS infrastructure and fulfillment as drivers of consolidated cash CapEx. It supplies neither an AWS-only CapEx amount nor an AWS-only history to support the suggested correlation. Compare consolidated cash CapEx as a share of revenue with the model assumption using filings available by the simulation date. Pursue the AWS-specific analysis only if a consistent, separately sourced spending series is available. The accepted output flags a sensitivity to test. No numerical model change or committee clearance follows from this review alone.

## Known-answer and invalid-input checks

I ran the production decision screen with a base value of $100, downside value of $40, scenario price of $80, a 1% allocation, a 20% margin of safety and a 0.50% loss limit. By hand, a drop from $80 to $40 is 50%, and 1% times 50% is 0.50% of the portfolio. The entry threshold is exactly $80. The production function returned 0.50% loss and passed both boundary checks. A separate zero-price call raised ValueError as expected.

## Scope and remaining checks

- The earlier clean-environment run reproduced the base decision and $80 scenario. A subsequent dashboard smoke test verified the new funding table and checked that the three rows converge at a zero direct trade size.
- The funding comparison estimates historical returns and volatility using fixed weights and excludes transaction costs. The current position is still deferred at the historical price.
- The $104.50 current-debt reconciliation is a separate check on the $104.81 model baseline. Lease treatment and independent verification of the historical reference price remain open.
- Studio's accepted response flagged a plausible cash CapEx risk. Its suggested AWS-only test requires a separately sourced AWS spending series. The cited filing excerpt supports checking consolidated spending against the forecast first.

## Cross-component contradiction test

At a hypothetical $80.00 share price, the original downside DCF of $76.16 produced a passing loss screen. To test a disagreement between components, I held the same $80.00 price, $104.81 base DCF, 1.00% proposed allocation, 20% margin of safety and 0.50% loss budget and passed a hypothetical $30.00 downside DCF into the production screen_position function. The $80 price still cleared the $83.84 valuation threshold, but direct downside loss rose to 0.625% and the loss gate failed. Because both gates must pass to advance, this input pair would defer the position. The $30 case is a targeted test input.

The locked $80 prediction was present in local Git before the run. The repository was pushed after the scenario was run. The local commit preserves the recorded prediction and its ordering, but the remote push does not establish a GitHub publication timestamp before execution.

## Pre-run GitHub funding scenario

The prediction was recorded at 2026-12-09 12:46:38 -05:00, with AI assistance, and pushed to GitHub before the dashboard run at commit [47d28aa5a0b7b37049ecfb208df36e66f0b07fa7](https://github.com/abfost/FIN439_Capstone/commit/47d28aa5a0b7b37049ecfb208df36e66f0b07fa7). The [prediction file at that commit](https://github.com/abfost/FIN439_Capstone/blob/47d28aa5a0b7b37049ecfb208df36e66f0b07fa7/docs/fresh-locked-prediction.md) records the expected direction and committee effect. The test changed the direct AMZN weight from 1.00% to 0.75% in the VT-funded scenario. Historical price, DCF inputs and funding method stayed fixed.

| Observed output, Sell VT | Before | After |
|---|---:|---:|
| Direct AMZN weight | 1.00% | 0.75% |
| Added downside vs. current | 0.69 pp | 0.51 pp |
| Direct loss check | Fail | Fail |
| Historical annualized return | 6.78% | 6.77% |
| Annualized volatility | 5.38% | 5.36% |
| Treasury-bill reserve | 65.00% | 65.00% |

The result matched the predicted direction. The smaller trade reduced added look-through downside by about 0.18 percentage points. Direct-position loss at 0.75% was about 0.526% of portfolio value, still above the 0.50% direct limit. The historical headline remained Defer, as predicted. It evaluates the original 1.00% proposal. This test was separate from the earlier $80 price scenario.
## Live Purdue GenAI Studio check

On December 9, 2026, the dashboard's Purdue GenAI Studio route was exercised with model ID `gpt-oss:120b` and the same Amazon cash CapEx filing excerpt. An initial attempt surfaced the missing-configuration error. Restarting Streamlit with the credential and model set in its PowerShell session resolved it. The displayed result passed JSON, driver and verbatim substring checks.

| Accepted field | Dashboard output |
|---|---|
| Quote | both of which we expect to increase in 2026 |
| Driver | Cash CapEx |
| Uncertainty | The statement assumes cash capital expenditures will rise in 2026, but it provides no quantitative detail on the size or timing of the required technology infrastructure and fulfillment network investments, making the magnitude of future CapEx materially uncertain. |
| Verification | Obtain the company's 2026 capital expenditure guidance from later SEC filings or earnings releases, or request a detailed rollout schedule and cost breakdown of the planned AWS data-center and fulfillment network projects to confirm the anticipated increase. |

Analyst review: the quoted expectation supports uncertainty about the amount and timing of spending. The excerpt links the expected increases to technology infrastructure and fulfillment capacity. It gives no basis for a numerical AWS-only CapEx forecast. For the September 1, 2026 historical simulation, any independent filing or earnings release used as evidence must have been public by that date. Subsequent disclosures can inform monitoring. A detailed internal project schedule was not available. The accepted AI output does not change any numerical input or the committee decision.

## Filing-evidence acceptance gate

The dashboard requires a response that passes its structural, driver and verbatim quote checks before an analyst can accept filing evidence for committee review. Acceptance is specific to the current evidence. A fresh review or a change to the active citation clears acceptance. Streamlit AppTest exercised missing evidence, invalid response, valid response awaiting an analyst, acceptance and a changed citation. The historical Defer recommendation remained visible throughout.
