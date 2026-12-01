# Experiment 07: Phase 3 baseline (screen by loss, then check stability)

## What I wanted to know

In experiments 05 and 06, I ran a stability check on **every** candidate. But the stable rule only ever picks from candidates whose loss is within a tolerance (for example 5%) of the best one. So the stability checks I ran on the other candidates were wasted: those candidates could never be picked.

Dania suggested the simplest Phase 3 baseline: **screen candidates by loss first, then run the stability check only on the ones within the tolerance.** I wanted to know how much time that saves, and whether it still picks the same model.

## What I did

I didn't run anything new. I replayed the runs I already have:

- Experiment 05, pool of 12 (random forest + gradient boosting), permutation SHAP: breast_cancer and spambase
- Experiment 06, pool of 6 random forests, permutation SHAP and TreeExplainer: breast_cancer, spambase and riccardo

For every run I already know each candidate's loss, its disagreement, and how many seconds its stability check took. For each tolerance (2%, 5%, 10%), my script `scripts/screening_baseline.py`:

1. finds the best loss and keeps only the candidates within the tolerance of it,
2. counts the full search time I measured, minus the stability checks of the candidates it skipped,
3. picks the kept candidate with the lowest disagreement.

Every candidate still gets its loss computed, because that is how I know which ones to keep. Only the stability check is skipped.

## What I found

Medians over repeats, at the 5% tolerance (full table: `analysis/screening_summary.md`):

| Runs | Dataset | Checked | All checks | Screening | Saved |
| --- | --- | --- | --- | --- | --- |
| exp05, permutation | breast_cancer | 4 of 12 | 43.1 s | 24.3 s | 46% |
| exp05, permutation | spambase | 1 of 12 | 84.7 s | 30.1 s | 64% |
| exp06, permutation | breast_cancer | 2 of 6 | 26.0 s | 13.5 s | 48% |
| exp06, permutation | spambase | 1 of 6 | 44.2 s | 12.7 s | 71% |
| exp06, permutation | riccardo | 2 of 6 | 26,015 s (7.2 h) | 9,176 s (2.5 h) | 65% |
| exp06, TreeExplainer | breast_cancer | 2 of 6 | 10.2 s | 7.2 s | 29% |
| exp06, TreeExplainer | spambase | 1 of 6 | 15.9 s | 8.5 s | 46% |
| exp06, TreeExplainer | riccardo | 2 of 6 | 1,134 s | 563 s | 50% |

1. **Screening saved about half the search time or more** on every dataset (29-71%).
2. **It picked the same model as checking everyone, every time.** That is expected: the stable rule only looks at candidates within the tolerance anyway, so the skipped checks never mattered. The saving is free for the stable rule.
3. **The saving is smaller with TreeExplainer**, because a stability check is already cheaper. But on riccardo it still cut about 9.5 minutes, because retraining big forests is still slow.
4. **The tolerance is a trade-off.** On riccardo at 2%, only the best-loss candidate was kept, so the pick was just the risk-only pick and stability made no difference. At 5%, two candidates were kept and stability chose a different model. A tighter tolerance saves more time, but leaves less room for stability to matter.
5. **The knee rule can't use this baseline**, because it needs the stability of every candidate to build its Pareto front.

## Limits

- This is a replay of measured times, not a new run. The stability check times don't depend on which other candidates are checked.
- The pools are small (6 or 12 candidates) and there is only one outer fold, and riccardo has one repeat.
- This baseline decides what to check only from loss. It doesn't use how expensive a check will be, or what we learn from earlier checks. That's what the adaptive strategies would add.

## How to run it

From the repo root:

```
python experiments/07_phase3_baseline/scripts/screening_baseline.py
```

It writes `analysis/screening_detail.csv` (every run and tolerance), `analysis/screening_summary.csv` and `analysis/screening_summary.md`.

*I used an AI assistant (Claude) to help write the script and this write-up; I checked the numbers against my results.*
