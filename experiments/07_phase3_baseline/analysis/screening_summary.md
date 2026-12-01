# Phase 3 baseline: screen by loss, then check stability

Medians over repeats. 'Checked' = candidates that got a stability check.

| Source | Explainer | Dataset | Tolerance | Checked | All checks (s) | Screening (s) | Saved | Pick |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp05 pool12 | permutation | breast_cancer | 2% | 3/12 | 43.1 | 22.9 | 49% | df617ef7fa25 |
| exp05 pool12 | permutation | breast_cancer | 5% | 4/12 | 43.1 | 24.3 | 46% | df617ef7fa25 |
| exp05 pool12 | permutation | breast_cancer | 10% | 4/12 | 43.1 | 24.3 | 46% | df617ef7fa25 |
| exp05 pool12 | permutation | spambase | 2% | 1/12 | 84.7 | 30.1 | 64% | bcffaa662a54 |
| exp05 pool12 | permutation | spambase | 5% | 1/12 | 84.7 | 30.1 | 64% | bcffaa662a54 |
| exp05 pool12 | permutation | spambase | 10% | 2/12 | 84.7 | 34.2 | 60% | bcffaa662a54 |
| exp06 rf_pool | permutation | breast_cancer | 2% | 2/6 | 26.0 | 13.5 | 48% | df617ef7fa25 |
| exp06 rf_pool | permutation | breast_cancer | 5% | 2/6 | 26.0 | 13.5 | 48% | df617ef7fa25 |
| exp06 rf_pool | permutation | breast_cancer | 10% | 2/6 | 26.0 | 13.5 | 48% | df617ef7fa25 |
| exp06 rf_pool | permutation | riccardo | 2% | 1/6 | 26,015.4 | 4,885.1 | 81% | 99c56a33fdd7 |
| exp06 rf_pool | permutation | riccardo | 5% | 2/6 | 26,015.4 | 9,175.8 | 65% | d35d29df0546 |
| exp06 rf_pool | permutation | riccardo | 10% | 2/6 | 26,015.4 | 9,175.8 | 65% | d35d29df0546 |
| exp06 rf_pool | permutation | spambase | 2% | 1/6 | 44.2 | 12.7 | 71% | 99c56a33fdd7 |
| exp06 rf_pool | permutation | spambase | 5% | 1/6 | 44.2 | 12.7 | 71% | 99c56a33fdd7 |
| exp06 rf_pool | permutation | spambase | 10% | 1/6 | 44.2 | 12.7 | 71% | 99c56a33fdd7 |
| exp06 rf_pool | tree | breast_cancer | 2% | 2/6 | 10.2 | 7.2 | 29% | df617ef7fa25 |
| exp06 rf_pool | tree | breast_cancer | 5% | 2/6 | 10.2 | 7.2 | 29% | df617ef7fa25 |
| exp06 rf_pool | tree | breast_cancer | 10% | 2/6 | 10.2 | 7.2 | 29% | df617ef7fa25 |
| exp06 rf_pool | tree | riccardo | 2% | 1/6 | 1,133.8 | 487.1 | 57% | 99c56a33fdd7 |
| exp06 rf_pool | tree | riccardo | 5% | 2/6 | 1,133.8 | 563.0 | 50% | d35d29df0546 |
| exp06 rf_pool | tree | riccardo | 10% | 2/6 | 1,133.8 | 563.0 | 50% | d35d29df0546 |
| exp06 rf_pool | tree | spambase | 2% | 1/6 | 15.9 | 8.5 | 46% | 99c56a33fdd7 |
| exp06 rf_pool | tree | spambase | 5% | 1/6 | 15.9 | 8.5 | 46% | 99c56a33fdd7 |
| exp06 rf_pool | tree | spambase | 10% | 1/6 | 15.9 | 8.5 | 46% | 99c56a33fdd7 |
