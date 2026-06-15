# AI Project Scorecard Skill

`ai-project-scorecard` is a Codex skill for evaluating AI project ideas before building. It forces ideas through market proof, competitor analysis, pricing evidence, acquisition clarity, delivery-chain length, AI leverage, and three self-rebuttal rounds.

## What It Helps With

- Score AI MVP ideas with a weighted 100-point rubric
- Kill weak ideas before wasting build time
- Require competitor and market evidence instead of vibes
- Compare 20-30 ideas in a matrix
- Pressure-test the top candidates with three rebuttal rounds
- Produce 7-day paid-validation plans and stop-loss lines

## Core Philosophy

Do not start from "what can AI generate?"

Start from:

1. Is this a good business opportunity?
2. Is there clear paid behavior and competitor evidence?
3. Can AI reduce the key cost or workflow friction?
4. Can paid demand be validated within 7 days?
5. Can the idea survive three rounds of rebuttal?

## Install

Copy the skill folder into your Codex skills directory:

```powershell
Copy-Item -Recurse .\ai-project-scorecard D:\codex\.codex\skills\
```

Or clone this repository directly into your skills folder:

```powershell
git clone <repo-url> D:\codex\.codex\skills\ai-project-scorecard
```

Restart Codex so the skill list refreshes.

## Example Prompt

```text
Use $ai-project-scorecard to evaluate 20 AI project ideas. Include competitor analysis, pricing evidence, first-channel acquisition, a weighted score, and three rebuttal rounds for the top 3.
```

## Included Script

Use `scripts/score_project.py` for deterministic weighted-score math:

```powershell
python .\scripts\score_project.py --file .\scores.json
```

Where `scores.json` contains 0-10 scores:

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

## Output

The skill produces:

- verdict: pass / kill / reposition / needs evidence
- score out of 100
- competitor landscape
- market and pricing evidence
- three rebuttal rounds
- revenue math
- 7-day validation plan
- stop-loss criteria
