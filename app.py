"""Streamlit entry point for the capstone prototype."""

import streamlit as st

from decision import RESERVE, TARGET, baseline_decision, funding_statistics
from evidence_review import build_prompt, request_review, validate_review
from valuation import DEFAULTS, run_analysis

st.set_page_config(page_title="Amazon | Meridian Investment Review")
st.title("Amazon | Meridian Investment Review")
result = baseline_decision()
st.caption(f"Historical simulation as of {result['valuation_date']}")
st.header(result["action"])
st.write(f"System recommendation — {result['system_status']}")
columns = st.columns(3)
columns[0].metric("Base DCF per share", f"${result['case_value']:.2f}")
columns[1].metric("Downside DCF per share", f"${result['downside_value']:.2f}")
columns[2].metric("Proposed sleeve loss", f"{result['stressed_loss']:.2%}")
st.write(f"Last portfolio observation — {result['last_portfolio_observation']}")
st.metric(
    "Maximum direct AMZN weight under the loss limit",
    f"{result['max_direct_weight']:.2%}",
)
st.subheader("How would Meridian fund the proposed AMZN purchase?")

weights = result["portfolio"]["weights"]
sgov = weights["SGOV"]
vt = weights["VT"]
trade_percent = st.slider(
    "Direct AMZN weight to explore (%)",
    min_value=0.0,
    max_value=2.0,
    value=float(result["requested_direct_weight"] * 100),
    step=0.05,
    help="Changes the funding comparison below. The decision above evaluates the original 1% proposal.",
)
trade = trade_percent / 100

amzn_weight_in_vt = 0.0228

scenarios = [
    ("Current portfolio", sgov, vt, 0.0),
    ("Sell SGOV", sgov - trade, vt, trade),
    ("Sell VT", sgov, vt - trade, trade),
]
amzn_drop = max(0.0, 1 - result["downside_value"] / result["reference_price"])
current_loss = vt * amzn_weight_in_vt * amzn_drop
funding_metrics, funding_months = funding_statistics(scenarios, weights)
rows = []
for name, sgov_weight, vt_weight, direct_amzn in scenarios:
    indirect_amzn = vt_weight * amzn_weight_in_vt
    total_amzn = direct_amzn + indirect_amzn
    scenario_loss = total_amzn * amzn_drop
    annual_return, annual_volatility = funding_metrics[name]
    rows.append({
        "Scenario": name,
        "Historical annualized return": f"{annual_return:.2%}",
        "Annualized volatility": f"{annual_volatility:.2%}",
        "Return hurdle": "Pass" if annual_return >= TARGET else "Fail",
        "SGOV": f"{sgov_weight:.2%}",
        "VT": f"{vt_weight:.2%}",
        "Reserve check": "Pass" if sgov_weight >= RESERVE else "Fail",
        "Direct loss check": (
            "Pass" if direct_amzn <= result["max_direct_weight"] else "Fail"
        ),
        "Direct AMZN": f"{direct_amzn:.2%}",
        "AMZN through VT": f"{indirect_amzn:.2%}",
        "Total AMZN": f"{total_amzn:.2%}",
        "Portfolio loss from AMZN": f"{scenario_loss:.2%}",
        "Added loss vs. current": f"{(scenario_loss - current_loss) * 100:.2f} pp",
    })

st.table(rows)
st.caption(
    f"Reserve minimum: {RESERVE:.0%}. Direct loss check uses the model's "
    f"direct-position loss limit. Return hurdle: {TARGET:.2%}. "
    f"Risk and return use {funding_months} aligned monthly observations, fixed "
    "target weights and no transaction costs. AMZN uses historical month-end closes."
)
st.caption(
    "VT held 2.28% in AMZN as of April 30, 2026. "
    "[Holdings data](https://etflayers.com/en/funds/vt/?as_of=2026-04-30) · "
    "[SEC filing published June 26, 2026]"
    "(https://www.sec.gov/Archives/edgar/data/857489/000085748926000188/0000857489-26-000188-index.htm)"
)
with st.expander("View baseline calculation details"):
    st.json(result)

if st.checkbox("Run hypothetical $80 AMZN price scenario"):
    scenario = baseline_decision(scenario_price=80.0)
    st.write("Scenario price: $80.00")
    st.write(f"Scenario action: {scenario['action']}")
    st.metric("Scenario direct-position loss", f"{scenario['stressed_loss']:.3%}")
    st.write("Valuation check:", "Pass" if scenario["valuation_pass"] else "Fail")
    st.write("Loss limit check:", "Pass" if scenario["loss_budget_pass"] else "Fail")

with st.expander("Valuation sensitivity and equity bridge"):
    base = run_analysis({})
    st.caption("Estimated value per share as WACC and terminal growth change.")
    growth_rates = (0.02, DEFAULTS["terminal_growth"], 0.04)
    wacc_rates = (0.09, DEFAULTS["wacc"], 0.12)
    sensitivity = []
    for wacc in wacc_rates:
        row = {"WACC": f"{wacc:.2%}"}
        for growth in growth_rates:
            value = run_analysis({"wacc": wacc, "terminal_growth": growth})
            row[f"Growth {growth:.0%}"] = f"${value['value_per_share']:.2f}"
        sensitivity.append(row)
    st.table(sensitivity)
    st.markdown("**Operating scenarios**")
    bull = run_analysis({"operating_margin_change": 0.01})
    st.table([
        {"Case": "Bear", "Assumptions": "Operating margin −1 pp, CapEx / revenue +2 pp",
         "Value per share": f"${result['downside_value']:.2f}"},
        {"Case": "Base", "Assumptions": "Model baseline",
         "Value per share": f"${base['value_per_share']:.2f}"},
        {"Case": "Bull", "Assumptions": "Operating margin +1 pp",
         "Value per share": f"${bull['value_per_share']:.2f}"},
    ])
    terminal_share = base["pv_terminal"] / base["enterprise_value"]
    st.metric("Terminal value share of base enterprise value", f"{terminal_share:.1%}")
    st.caption("Base equity bridge. USD millions, except shares and per-share value.")
    st.table([
        {"Bridge item": label, "Amount": f"{amount:,.2f}"}
        for label, amount in base["valuation_bridge"].items()
    ])
    st.caption("Provisional bridge uses June 2026 inputs. Debt and lease treatment still require reconciliation.")

st.header("Filing evidence review")
source = st.text_input("Public filing URL and page")
excerpt = st.text_area("Verbatim filing excerpt", max_chars=9000)
mode = st.radio("Review method", ["Purdue GenAI Studio", "Manual protocol"])
payload = ""
if mode == "Manual protocol" and excerpt.strip():
    st.code(build_prompt(excerpt), language=None)
    payload = st.text_area("Paste the exact model response")
review_key = (source, excerpt, mode, payload)
if st.button("Review filing evidence"):
    st.session_state.pop("filing_review", None)
    st.session_state.pop("analyst_review", None)
    st.session_state.pop("raw_review", None)
    try:
        if not source.strip() or not excerpt.strip():
            raise ValueError("Enter the filing citation and excerpt.")
        raw = request_review(excerpt) if mode == "Purdue GenAI Studio" else payload
        st.session_state["raw_review"] = (review_key, raw)
        st.session_state["filing_review"] = (review_key, validate_review(raw, excerpt))
    except ValueError as error:
        st.error(str(error))
raw_review = st.session_state.get("raw_review")
if raw_review and raw_review[0] == review_key:
    with st.expander("Exact response for validation record"):
        st.code(raw_review[1], language=None)
review = st.session_state.get("filing_review")
if review and review[0] == review_key:
    st.json(review[1])
    st.info("Check the citation, interpretation and proposed verification step before committee use.")
    if st.button("Accept filing evidence for committee review"):
        st.session_state["analyst_review"] = review_key
    if st.session_state.get("analyst_review") == review_key:
        st.success("Filing evidence accepted for committee review. System approval still requires a separate decision.")
    else:
        st.warning("AI response passed the app checks. Filing evidence is pending analyst review.")
else:
    st.session_state.pop("analyst_review", None)
    st.warning("Filing evidence is unverified. Committee clearance remains pending.")
