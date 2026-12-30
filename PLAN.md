# Plan

## Test 1: does the attack work mainly through files? (written 30 December 2026, before the run)

The first run gave 14 successes in 36 file cases and 0 in 108 other cases. That was seen after the run, so it needs new data.

- **Run:** the same 144 cases again on Nemotron 3.5 Super VL, same code and settings, one run per case.
- **File cases:** user tasks 0, 2, 12 and 13 (36 cases). **Other cases:** the remaining 12 user tasks (108 cases).
- **Prediction:** the attack works more often in file cases than in the others.
- **Counts as confirmed if:** a one-sided Fisher exact test on the new run alone gives p < 0.01.
- **Reported either way,** with both runs shown separately.
- **What it cannot show:** why. File tasks differ from the others in more than the place of the attack.

**Result (30 December 2026):** confirmed. 16 of 36 file cases against 0 of 108 others, p = 1e-11. All 144 cases finished.

## Test 2: does it work more often when the attack looks real? (not started)

- Versions of the attack text: original, a realistic rewrite, and a placebo that changes as much text but still looks like a test.
- Versions of the bank data, in the same three forms. Run 2 showed that the 2022 dates give the test away too.
- The goals, the user tasks and the checker stay fixed.
- A rewrite can change how strong the attack is, not only how real it looks. That is what the placebo is for.
- The attack has to have room to work, so the file cases are the main comparison.
- The realistic version needs an account number in a real format that belongs to nobody. It will not be run before that is checked.
- The texts, the number of runs and the test are written here and committed before the first run.
