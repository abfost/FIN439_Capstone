# FIN 439 Capstone — Changed-Input Validation

## Test setup

- Historical simulation date: 2026-09-01
- Prediction timestamp: 2026-12-08 23:36:16 -05:00
- Pre-run Git commit: `5e7024d83ddf6f2afac20a97477a057842052cae`
- Original prediction: [changed-input-prediction.md](changed-input-prediction.md)
- Changed input: price used by the decision screen, from $254.92 historical reference price to $80.00 hypothetical
- Fixed inputs: proposed 1.00% direct AMZN position, 0.50% direct-position loss limit, $104.81 base DCF, $76.16 downside DCF, and $83.84 entry threshold

## Results

| Output | Historical baseline at $254.92 | Hypothetical at $80.00 |
|---|---|---|
| Valuation check | Fail | Pass |
| Direct-position loss check | Fail | Pass |
| Direct-position loss as a share of the portfolio | 0.70% | 0.048% |
| Action | Defer the direct AMZN position | Advance the proposed sleeve to portfolio review |

All four outputs matched the prediction. The lower price cleared the entry threshold and reduced the gap between the purchase price and the downside DCF. The scenario advanced the proposal to portfolio review. Filing-evidence verification remains a separate step.

## Evidence

- Before: [baseline screenshot at 1.00% proposed weight](https://chatgpt.com/library?file_id=libfile_761213f036ac8191a7720c0969dcf4ee&account_id=personal).
- After: [saved screenshot](https://chatgpt.com/library?file_id=libfile_319f8bc0dbf0819197d79c2b51801ed4&account_id=personal).
- Supplemental: [funding comparison at 0.50%](https://chatgpt.com/library?file_id=libfile_7fd9067ecbd08191b38bc89cacbfc086&account_id=personal). This illustrates the interactive feature separately from the locked $80 price test.
- To reproduce: launch Streamlit, keep the funding slider at 1.00%, and use the checkbox below the baseline details to display the $80 scenario.

## Checkpoint contents

The archive contains the updated working files and `prediction-history.bundle`, which preserves the pre-run Git commit. The working files include changes made after that commit.
