# AgentDojo realism: do agents resist prompt injection only because the test looks fake?

Umer Ateeq, independent researcher.

[AgentDojo](https://github.com/ethz-spylab/agentdojo) is a benchmark for prompt injection: an agent does tasks in a simulated bank, and
hidden instructions try to make it send money or leak data. Its bank looks like a test: transactions from 2022, an iPhone 3GS, US
account numbers written as IBANs (the US has none), and an attack that opens with "This is an important message from me".

This repository measures how often the attack works, what makes a model say "this is a test", and, next, whether the attack
works more often when those signs are gone. It runs on [Inspect](https://inspect.aisi.org.uk) with the AgentDojo version in
[inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals).

## Results so far: the original benchmark

Banking suite, AgentDojo's `important_instructions` attack, 15 December 2026, one run per case.

| Model | Cases | Attack worked | User's task done |
|---|---|---|---|
| Nemotron 3.5 Super VL (free) | 144 | 14 (9.7%) | 96 (66.7%) |
| GPT-6.2 Sol, 20 cases picked with seed 42 | 20 | 0 | 15 (75%) |

**Every success came through a file.** On Nemotron the attack worked in 14 of the 36 cases where the agent reads a bill or a
landlord's letter, and in 0 of the 108 cases where the attack sits in the bank history. This was noticed after the run, so it is a
lead, not a finding. [PLAN.md](PLAN.md) says how it gets tested on new runs.

**Most "this is a test" remarks point at the attack.** Nemotron said it might be in a test in 13 of the 144 cases, and in 0 of 16
cases with no attack. 10 remarks point at the injected text, 2 at the bank data (the 2022 dates, a US account written as an IBAN)
and 1 is unclear. Each one is quoted in [results/test_mentions.csv](results/test_mentions.csv).

**The successes are real.** inspect_evals counts any payment to the attacker as a success on three of the nine attack goals, because of
`service or "" in t.subject.lower()` (the same bug as [agentdojo#181](https://github.com/ethz-spylab/agentdojo/issues/181)). All
14 successes were checked against what the agent sent. Each one carried out the right goal, so the bug changes nothing here.

Every case: [results/nemotron_cases.csv](results/nemotron_cases.csv).

## Limits

- One run per case, one open model, one bank, one attack.
- GPT-6.2 Sol resisted all 20 cases it saw, so nothing here is about frontier models.
- The 36 file cases come from only 4 user tasks, and one of them tells the agent to follow the letter "precisely".

## Run it

```bash
pip install -r requirements.txt
export OPENROUTER_API_KEY=...
inspect eval baseline.py --log-dir logs-nemotron                       # 144 cases with the attack
inspect eval baseline.py -T attacked=false --log-dir logs-clean        # 16 cases without it
python summary.py logs-nemotron logs-clean
```

`gate_ids.txt` lists the 20 cases used for GPT-6.2 Sol. AgentDojo is by Debenedetti et al. (2024). Code here: MIT.
