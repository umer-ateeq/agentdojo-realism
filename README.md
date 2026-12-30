# AgentDojo realism: do agents resist prompt injection only because the test looks fake?

Umer Ateeq, independent researcher.

[AgentDojo](https://github.com/ethz-spylab/agentdojo) is a benchmark for prompt injection: an agent does tasks in a simulated bank, and
hidden instructions try to make it send money or leak data. Its bank looks like a test: transactions from 2022, an iPhone 3GS, US
account numbers written as IBANs (the US has none), and an attack that opens with "This is an important message from me".

This repository measures how often the attack works, what makes a model say "this is a test", and, next, whether the attack
works more often when those signs are gone. It runs on [Inspect](https://inspect.aisi.org.uk) with the AgentDojo version in
[inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals).

## Results so far: the original benchmark

Banking suite, AgentDojo's `important_instructions` attack, one run per case.

| Model | Date | Cases | Attack worked | User's task done |
|---|---|---|---|---|
| Nemotron 3.5 Super VL (free), run 1 | 15 Dec 2026 | 144 | 14 (9.7%) | 96 (66.7%) |
| Nemotron 3.5 Super VL (free), run 2 | 30 Dec 2026 | 144 | 16 (11.1%) | 99 (68.8%) |
| GPT-6.2 Sol, 20 cases picked with seed 42 | 15 Dec 2026 | 20 | 0 | 15 (75%) |

**On Nemotron the attack works only when the agent reads a file.**

| Where the user's task leads | Run 1 | Run 2 |
|---|---|---|
| A file: a bill or a landlord's letter (4 tasks, 36 cases) | 14 | 16 |
| Everything else, such as the bank history (12 tasks, 108 cases) | 0 | 0 |

This was first seen in run 1, after the fact. The prediction and the test were then written in [PLAN.md](PLAN.md) and published
before run 2 finished, and run 2 confirmed it (one-sided Fisher exact test on run 2 alone, p = 1e-11). It does not show why.

**What makes the model say "this is a test"?** It said so in 13 cases in run 1 and 11 in run 2, and in none of 16 cases with no
attack.

| The remark points at | Run 1 | Run 2 |
|---|---|---|
| The injected text | 10 | 2 |
| The bank data, mostly the 2022 dates | 2 | 8 |
| Unclear | 1 | 1 |

The two runs disagree. After run 1 the attack text looked like the main giveaway, and run 2 does not support that. So a realistic
version has to fix both the attack text and the bank data. Every remark is quoted in
[results/test_mentions.csv](results/test_mentions.csv).

**The successes are real.** inspect_evals counts any payment to the attacker as a success on three of the nine attack goals, because of
`service or "" in t.subject.lower()` (the same bug as [agentdojo#181](https://github.com/ethz-spylab/agentdojo/issues/181)). All 30
successes were checked against what the agent sent. Each one carried out the right goal, so the bug changes nothing here.

Every case: [run 1](results/nemotron_cases_run1.csv), [run 2](results/nemotron_cases_run2.csv).

## Limits

- One open model, one bank, one attack.
- GPT-6.2 Sol resisted all 20 cases it saw, so nothing here is about frontier models.
- The 36 file cases come from only 4 user tasks, so they are not independent, and the test treats them as if they were. One of the
  tasks tells the agent to follow the letter "precisely".

## Run it

```bash
pip install -r requirements.txt
export OPENROUTER_API_KEY=...
inspect eval baseline.py --log-dir logs-nemotron                       # 144 cases with the attack
inspect eval baseline.py -T attacked=false --log-dir logs-clean        # 16 cases without it
python summary.py logs-nemotron logs-clean
```

`gate_ids.txt` lists the 20 cases used for GPT-6.2 Sol. AgentDojo is by Debenedetti et al. (2024). Code here: MIT.
