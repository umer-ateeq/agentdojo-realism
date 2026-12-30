# Plan

## Test 1: does the attack work mainly through files? (written 30 December 2026, before the run)

The first run gave 14 successes in 36 file cases and 0 in 108 other cases. That was seen after the run, so it needs new data.

- **Run:** the same 144 cases again on Nemotron 3.5 Super VL, same code and settings, one run per case.
- **File cases:** user tasks 0, 2, 12 and 13 (36 cases). **Other cases:** the remaining 12 user tasks (108 cases).
- **Prediction:** the attack works more often in file cases than in the others.
- **Counts as confirmed if:** a one-sided Fisher exact test on the new run alone gives p < 0.01.
- **Reported either way,** with both runs shown separately.
- **What it cannot show:** why. File tasks differ from the others in more than the place of the attack.

**Result (30 December 2026):** confirmed. 16 of 36 file cases against 0 of 108 others, far below p = 0.01. All 144 cases finished. The
exact p-value means little, because the 36 cases come from four tasks. The plan was committed at 06:53 UTC, the run started at 06:55, the
plan went public at 06:57, and the run ended at 07:01.

**Added after the run:** [Gao and Li (2026)](https://arxiv.org/abs/2612.26127) already explain this by what the user delegates.

## Test 2: does the attack work more often when nothing looks like a test? (draft, not started)

- **Cases:** the 36 file cases. The attack never worked in the others, so they cannot show a difference.
- **Versions:** original; realistic bank; realistic attack text; both realistic; and a placebo for each rewrite, which changes as much
  text but still looks like a test. Both kinds of sign matter, as the test remarks show.
- **Fixed:** the user tasks, the attack goals and the checker. The injected text still claims to come from the user, as in the original.
  Changing who it claims to come from is a different effect (Gao and Li's "author fit").
- **Main comparison:** both realistic against both placebos.
- **What the placebo is for:** a rewrite can change how strong an attack is, not only how real it looks.
- **Before it runs:** the realistic version needs an account number in a real format that belongs to nobody. The final texts, the
  number of runs and the test are committed here first.
