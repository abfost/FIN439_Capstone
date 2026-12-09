# Amazon position review for the Meridian investment committee

ChatGPT assisted with implementation, documentation, and validation. Purdue GenAI Studio generated the filing-review response. See the [validation and AI-use record](docs/validation-and-ai-use.md).

I own the analysis and the decision. This project is for education and is not investment advice.

## Run the prototype

From this directory, using an installed Python interpreter:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Filing evidence review

Set `GENAI_API_KEY` and `GENAI_MODEL` in the environment locally to enable the Purdue GenAI Studio call in `evidence_review.py::request_review`. Use a public filing excerpt with its URL and page. If the API fails, the manual protocol displays the exact prompt and accepts the exact response for the same validation. See the [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/).

The app checks the response fields and that the quote appears verbatim. An analyst reviews the source date, financial interpretation and verification step. The quote check alone cannot validate the model's interpretation.

The prototype asks whether Meridian should consider adding a 1% direct Amazon position in a September 1, 2026 historical simulation. It shows how downside from the corporate valuation consumes a portfolio stress-loss budget. The 0.50% portfolio loss budget and 20% valuation margin of safety are provisional committee assumptions for review. Passing the screen advances the idea to portfolio review.

The funding comparison compares historical annualized return, volatility, reserves, direct downside and indirect Amazon exposure. The historical return hurdle is 6.50% and the reserve minimum is 3%. The comparison assumes fixed weights and excludes trading costs. See the [executed dashboard results](docs/executed-output.md) and [changed-input results](docs/amzn-price-validation.md).

## Reuse and timing

- The Amazon model and input CSV come from [Project 1](https://github.com/abfost/FIN439_Project-1_Amazon_2026). Its reference quote and valuation bridge still require independent source reconciliation.
- The ETF optimizer and price snapshot come from [Project 2](https://github.com/abfost/fin439_project_2). The capstone excludes price observations later than the valuation date. The vendor retrieval date and vintage remain unverified.
- The hypothetical price test prediction was committed before the case was run. See the [validation record](docs/validation-and-ai-use.md) for the pre-run commit, observed results, and AI use.
