# AI Project Scorecard

Stop building AI products just because the model can generate something.

`ai-project-scorecard` is a Codex skill for founders, indie hackers, product builders, and solo makers who want to evaluate AI project ideas with market evidence before writing code.

It forces every idea through:

- market demand
- paid behavior
- competitor gaps
- acquisition channels
- delivery-chain length
- AI leverage
- data dependency
- revenue math
- risk
- three rounds of self-rebuttal

The goal is simple: **kill weak AI ideas early and find the few worth validating.**

## Why This Exists

Most bad AI projects fail the same way:

```text
Cool AI output -> quick MVP -> no clear buyer -> weak differentiation -> no paid users
```

This skill reverses the order:

```text
Paid problem -> competitor gap -> reachable users -> short delivery chain -> AI leverage -> MVP
```

If an idea cannot survive competitor research, pricing evidence, acquisition planning, and rebuttal, it should not become a product yet.

## Use Cases

Use this skill when you want to:

- score one AI startup/MVP idea
- compare 20-30 possible AI project directions
- find niche or blue-ocean AI opportunities
- validate whether an idea has paid demand
- identify why an AI tool is too generic
- pressure-test project ideas before building
- create a 7-day paid validation plan
- define stop-loss criteria before wasting time

## What Makes It Different

This is not a generic brainstorming prompt.

It explicitly rejects ideas that:

- are only prompt/report/template generators
- require long manual service chains
- depend on private company data before value appears
- lack existing paid alternatives
- have no low-cost first-user channel
- can be trivially replaced by ChatGPT
- carry high legal, medical, financial, or compliance risk at low prices

## Scoring Rubric

Each dimension is scored from 0 to 10 and weighted to 100.

| Dimension | Weight | What Good Looks Like |
|---|---:|---|
| Pain intensity | 12 | Clear money, time, status, risk, or revenue pain |
| Payment evidence | 12 | Users already pay software, services, templates, agencies, or platforms |
| Competitor gap | 12 | Competitors are too heavy, expensive, enterprise, generic, or ignore a segment |
| Acquisition clarity | 12 | Clear keywords, communities, app-store searches, content hooks, or marketplace entry |
| Short delivery chain | 10 | Simple user input, immediate output, inspectable result |
| AI leverage | 10 | AI automates at least 60% of the costly step |
| Low data dependency | 8 | Works from one prompt, screenshot, file, or public data |
| Differentiation | 8 | Clear reason not to use ChatGPT, a template, or incumbent |
| Market space | 6 | Big market with a narrow, reachable wedge |
| Revenue model | 6 | Pricing math can reach meaningful monthly revenue without huge scale |
| Risk control | 4 | Low compliance, privacy, platform, and refund risk |

Interpretation:

| Score | Verdict |
|---:|---|
| 80+ | Strong candidate. Run paid validation immediately. |
| 70-79 | Promising. Prove the weakest dimension. |
| 60-69 | Weak. Test only if very cheap. |
| <60 | Reject unless new evidence appears. |

## Three Rebuttal Rounds

Every serious candidate must survive three attempts to kill it.

1. **Market and competitor rebuttal**  
   Are incumbents already good enough? Is the gap real?

2. **Acquisition and payment rebuttal**  
   Where do the first 100 users come from? What proves willingness to pay?

3. **Delivery, risk, and moat rebuttal**  
   Is the workflow too long? Does it require expert review? Can ChatGPT or a platform absorb it?

If a rebuttal holds, the idea is killed or repositioned.

## Example Prompt

```text
Use $ai-project-scorecard to evaluate 30 AI project ideas.

For each idea, include market evidence, competitor analysis, pricing evidence,
first acquisition channel, service-chain length, AI leverage, and a score.

Deep-dive the top 3 with three rebuttal rounds, revenue math,
a 7-day paid validation plan, and stop-loss criteria.
```

## Example Output Shape

```markdown
## Verdict
Decision: Reposition
Score: 68/100
Confidence: medium

## One-Line Idea
Freelance designers use the tool to turn messy client feedback into scoped revision tasks without long clarification calls.

## Competitor Landscape
| Competitor Type | Examples | Pricing/Traction | Weakness |
|---|---|---:|---|
| Generic AI chat | ChatGPT, Claude | Mass adoption | Not workflow-specific |
| Project tools | Notion, Asana | Subscription | Do not parse client feedback |
| Human service | PM/freelance ops assistants | Hourly | Expensive and slow |

## Three Rebuttal Rounds
Round 1: Competitors are strong, but none focuses on revision-scope extraction.
Result: Pass with narrower positioning.

Round 2: First users can be reached through freelance design communities and "client feedback revision" content.
Result: Needs evidence.

Round 3: Delivery is short if the output is a task list, not project management.
Result: Pass.

## Stop-Loss Line
Kill if 20 target freelancers produce fewer than 3 paid tests within 7 days.
```

## Install

Clone directly into your Codex skills folder:

```powershell
git clone https://github.com/soup-rolls/ai-project-scorecard D:\codex\.codex\skills\ai-project-scorecard
```

Or copy the folder manually:

```powershell
Copy-Item -Recurse .\ai-project-scorecard D:\codex\.codex\skills\
```

Restart Codex so the skill list refreshes.

## Included Script

Use the score script for deterministic weighted-score math:

```powershell
python .\scripts\score_project.py --file .\scores.json
```

Example `scores.json`:

```json
{
  "pain": 8,
  "payment": 7,
  "gap": 7,
  "acquisition": 6,
  "delivery": 8,
  "ai": 7,
  "data": 8,
  "differentiation": 6,
  "market": 7,
  "revenue": 6,
  "risk": 8
}
```

Output:

```json
{
  "total": 70.8,
  "verdict": "promising; validate weakest dimension"
}
```

## Best For

- solo founders
- indie hackers
- AI tool builders
- product managers
- creators evaluating micro-SaaS ideas
- anyone tempted to build before validating

## Not For

- generating random startup ideas with no market research
- justifying a favorite idea after the fact
- replacing legal, financial, medical, or regulated professional advice
- predicting guaranteed startup success

## License

MIT
