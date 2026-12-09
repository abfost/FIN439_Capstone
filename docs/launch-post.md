# What would make a 1% Amazon position worth taking?

*By Aly Foster · FIN 439 Capstone*

I built this dashboard as a course project and educational simulation for a hypothetical investment committee. I used ChatGPT to help draft, implement, and test parts of the project, and Purdue GenAI Studio to review a public filing excerpt. I ran the scenario and reviewed the evidence behind the recommendation. I own the analysis and the decision. The results use a historical September 1, 2026 simulation. This project is for education and is not investment advice.

A 1% position sounds small. But once I started working through what Meridian would have to sell to buy Amazon, I realized I was answering two questions at once. Is Amazon attractive at the price in my model? And if it is, which part of the existing portfolio should pay for it?

I built the **Amazon | Meridian Investment Review** dashboard to put both questions on the same screen. It connects a discounted cash-flow model to a portfolio that starts with 65% in Treasury bills through SGOV and 35% in global equities through VT. The dashboard compares two ways to add Amazon, then shows where each proposal stands against the portfolio's return, reserve, and downside checks.

## What the dashboard showed

My base estimate for Amazon was **$104.81 per share**. The bear case was **$76.16**, and an illustrative bull case reached **$116.56**. Against the historical reference price of **$254.92** used in the model, all three gave me a reason to wait. The base case and a 20% margin of safety produced an entry threshold of **$83.84**. If the stock fell to the bear value, the new 1% holding would cost about **0.70% of the portfolio**, above the **0.50%** direct-position loss limit.

The funding choice still mattered. In the historical comparison, selling Treasury bills to buy Amazon produced a **6.86% annualized return and 5.53% volatility**. Selling global equities produced **6.78% return and 5.38% volatility** and preserved the 65% Treasury-bill reserve. Selling VT also reduced some of the Amazon exposure the portfolio already held indirectly. I used a dated holdings snapshot to estimate that exposure and 59 aligned monthly returns to compare the trades. Those results assume fixed weights and exclude trading costs.

## What would change my decision?

I ran a scenario with a hypothetical **$80 price** and kept the proposed position at 1%. At that price, Amazon cleared the entry threshold and the direct downside loss dropped to **0.048% of the portfolio**. The app moved the proposal from **Defer** to **Advance to portfolio review**.

That outcome makes the next step specific. If the price reaches the entry threshold and the downside check passes under refreshed assumptions, the committee can reopen the proposal. It can then choose a funding source, check concentration and trading costs, and review the updated evidence before approving a position.

The test also made me pay more attention to the inputs behind the threshold. About **83% of the base enterprise value** comes from terminal value. Holding WACC at 10.53% and changing long-run growth from 2% to 4% moved the estimate from **$93.77 to $119.21**. I added that range to the dashboard so someone reviewing the recommendation can see how far a reasonable change in one input moves the answer.

## Where AI helped

I used Purdue GenAI Studio to review an Amazon filing excerpt about capital spending. It identified a useful question. What happens to free cash flow if infrastructure and fulfillment spending rise before revenue catches up?

Its proposed follow-up was to compare AWS infrastructure spending with later AWS revenue growth. I qualified that suggestion because the excerpt gives consolidated cash CapEx and identifies multiple spending drivers. My first check would be to compare company-wide cash CapEx as a percentage of revenue with the model. I would need a separately sourced spending series to test the AWS-specific relationship. The dashboard checks that the quote matches the excerpt. Assessing whether the quote supports the interpretation is part of the analyst's review.

## Where I landed

I would **defer the 1% position at the historical reference price** and **revise the system before relying on it for an investment decision**. The equity bridge still needs a consistent treatment of leases, and the funding comparison needs a trading-cost check before it can support a real allocation.

In a walkthrough, I would start at the historical decision, move the position slider from 1% to 0.50%, and compare the funding choices. Then I would return to the original position size and run the $80 price scenario. That shows the committee both ways the situation could change: a smaller trade can reduce portfolio risk, and a lower price can change whether the stock is attractive in the first place.
