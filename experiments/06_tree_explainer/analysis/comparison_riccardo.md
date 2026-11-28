### riccardo (20000 rows, 4296 features)

- permutation: 1 repeat(s), complete
- tree: 1 repeat(s), complete

| candidate | trees | risk (Brier) | SHAP s (permutation) | stability s (permutation) | disagreement (permutation) | rank (permutation) | SHAP s (tree) | stability s (tree) | disagreement (tree) | rank (tree) | SHAP speed-up |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 588f99a921dd | 200 | 0.1610 | 4086.89 | 4105.59 | 0.707 | 6 | 0.17 | 16.47 | 0.653 | 6 | 24347x |
| 93c3af789f62 | 400 | 0.1145 | 3838.36 | 4024.71 | 0.443 | 4 | 0.53 | 173.90 | 0.318 | 4 | 7236x |
| 99c56a33fdd7 | 400 | 0.0719 | 4353.79 | 4408.88 | 0.508 | 5 | 0.44 | 49.47 | 0.352 | 5 | 9898x |
| 30682ab8a273 | 600 | 0.1144 | 4132.57 | 4389.05 | 0.394 | 2 | 0.41 | 237.03 | 0.265 | 1 | 9974x |
| d35d29df0546 | 600 | 0.0741 | 4207.82 | 4290.70 | 0.407 | 3 | 0.53 | 75.92 | 0.285 | 2 | 7903x |
| df617ef7fa25 | 600 | 0.1479 | 4164.01 | 4320.21 | 0.353 | 1 | 0.25 | 143.43 | 0.303 | 3 | 16781x |

**Selections**

| selector | permutation | tree | same? |
|---|---|---|---|
| risk_only | 99c56a33fdd7 | 99c56a33fdd7 | yes |
| stable_5pct | d35d29df0546 | d35d29df0546 | yes |
| knee | d35d29df0546 | d35d29df0546 | yes |

Stability ranking identical across explainers: False
