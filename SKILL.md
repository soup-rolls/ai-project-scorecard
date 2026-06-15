---
name: ai-project-scorecard
description: Evaluate, compare, and pressure-test AI project ideas before building. Use when the user asks whether an AI project is worth doing, wants project scoring, market validation, competitor analysis, monetization forecasts, blue-ocean/niche opportunities, self-rebuttal, stop-loss criteria, or a ranked matrix of AI startup/MVP ideas.
---

# AI Project Scorecard

Use this skill to avoid idea-first optimism. Start from business quality, not from "what AI can generate." A project is not good merely because AI can produce a report, prompt, letter, or evidence pack.

## Core Rule

Evaluate in this order:

1. Is this a good business opportunity?
2. Is there clear market and competitor evidence?
3. Can AI reduce the key cost or friction?
4. Can the first paid validation happen within 7 days?
5. Can the idea survive three rounds of self-rebuttal?

If a project fails a hard gate, kill it quickly and move on.

## Required Evidence

When current market facts, competitors, pricing, app downloads, regulations, or platform dynamics matter, browse current sources. Clearly separate:

- observed facts from sources
- inferred judgments
- assumptions
- unknowns that affect confidence

For each serious candidate, collect:

- direct competitors
- indirect competitors
- platform/big-tech threats
- artificial-service competitors such as agencies, freelancers, consultants, or templates
- free substitutes such as ChatGPT, spreadsheets, community posts, and templates
- pricing, public download count, review count, search volume, traffic, or other traction proxy where available
- user acquisition channels and search/content keywords

## Hard Kill Gates

Reject the project if any of these are true:

- It requires ongoing manual service to deliver the core value.
- It requires complex private company data, bank access, email access, CRM access, medical records, or other high-trust integration before value appears.
- The user has no existing paid alternative or clear willingness to pay.
- There is no low-cost path to the first 100 target users.
- The service chain is long: collect data, interpret context, follow up, negotiate, handle disputes, and provide outcome support.
- AI only writes generic copy or prompts and does not reduce the key workflow cost.
- A platform or giant can trivially bundle the feature and the idea has no wedge.
- The value depends on legal, medical, financial, or regulated advice with low pricing.
- It cannot be validated with real payment or a serious purchase signal within 7 days.

## Weighted Score

Score each dimension from 0 to 10, multiply by weight, and total to 100.

| Dimension | Weight | What Good Looks Like |
|---|---:|---|
| Pain intensity | 12 | Clear money, time, status, risk, or revenue pain |
| Payment evidence | 12 | Users already pay software, services, templates, agencies, or platforms |
| Competitor gap | 12 | Competitors are too heavy, too expensive, too enterprise, too generic, or ignore a segment |
| Acquisition clarity | 12 | Clear keywords, communities, app-store searches, content hooks, or marketplace entry |
| Short delivery chain | 10 | User input is simple, output is immediate, outcome is easy to inspect |
| AI leverage | 10 | AI automates at least 60% of the costly step with checkable output |
| Low data dependency | 8 | Works from one prompt, one screenshot, one file, or public data |
| Differentiation | 8 | Clear reason not to use ChatGPT, a template, or incumbent |
| Market space | 6 | Big market with a narrow, reachable wedge |
| Revenue model | 6 | Pricing math can reach meaningful monthly revenue without huge scale |
| Risk control | 4 | Low compliance, privacy, platform, and refund risk |

Interpretation:

- 80+: strong candidate, run paid validation immediately.
- 70-79: promising but needs proof on the weakest dimension.
- 60-69: only test if cheap and fast.
- below 60: reject unless new evidence appears.

## Three-Round Self-Rebuttal

A candidate only passes after three rounds. Each round must attempt to kill the idea.

### Round 1: Market and Competitor Rebuttal

Ask:

- Are there already strong direct or indirect competitors?
- Are they better positioned, cheaper, or already embedded in the workflow?
- Is the "gap" real, or only a weaker version of an existing product?

If rebuttal holds, kill or reposition.

### Round 2: Acquisition and Payment Rebuttal

Ask:

- Where do the first 100 users come from without paid ads?
- What exact search query, community, store keyword, or content hook reaches them?
- What existing behavior proves payment?
- Is the expected price high enough to justify effort?

If no credible first-channel exists, kill.

### Round 3: Delivery, Risk, and Moat Rebuttal

Ask:

- Is the workflow longer than it looked?
- Does it require sensitive data or expert review?
- Does an error create serious liability or support burden?
- Can ChatGPT or an incumbent do this well enough?
- Can the product improve with usage or niche data?

If the answer exposes a long service chain or high-risk low-price work, kill.

## Output Format

For a single project:

```markdown
## Verdict
Decision: Pass / Kill / Reposition / Needs evidence
Score: X/100
Confidence: low / medium / high

## One-Line Idea
[Specific user] uses [product] to [paying outcome] without [current pain].

## Market Evidence
- ...

## Competitor Landscape
| Competitor Type | Examples | Pricing/Traction | Weakness |
|---|---|---:|---|

## Scorecard
| Dimension | Score | Weight | Weighted | Reason |
|---|---:|---:|---:|---|

## Three Rebuttal Rounds
Round 1: ...
Result: Pass/Kill/Reposition

Round 2: ...
Result: Pass/Kill/Reposition

Round 3: ...
Result: Pass/Kill/Reposition

## Revenue Math
- First paid validation:
- 30-day revenue scenario:
- 90-day revenue scenario:
- 6-month conservative scenario:

## 7-Day Validation Plan
1. ...

## Stop-Loss Line
- Kill if ...
```

For multiple ideas, first produce a matrix and only deep-dive the top 3:

```markdown
| Idea | Score | Main Competitor Gap | First Channel | Price Hypothesis | Kill Risk |
|---|---:|---|---|---|---|
```

## References

- Read `references/scorecard.md` when you need a concise checklist or scoring rubric.
- Run `scripts/score_project.py` when you want deterministic weighted-score math from 0-10 dimension scores.
