"""Phase 3 baseline: screen by loss first, then run stability checks only on
candidates within a tolerance of the best loss.

This is a replay of runs I already did (experiments 05 and 06), not a new run.
For every run I know each candidate's loss, its disagreement, and how many
seconds its stability check took. So I can work out what the cost would have
been if I had skipped the stability check for candidates whose loss was too high.

Run from the repo root:
    python experiments/07_phase3_baseline/scripts/screening_baseline.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "experiments" / "07_phase3_baseline" / "analysis"

# Which saved runs to replay: (label, explainer, folder with dataset/repN folders)
SOURCES = [
    ("exp05 pool12", "permutation", ROOT / "experiments/05_phase2/results/pool12"),
    ("exp06 rf_pool", "permutation", ROOT / "experiments/06_tree_explainer/results/rf_pool_permutation"),
    ("exp06 rf_pool", "tree", ROOT / "experiments/06_tree_explainer/results/rf_pool_tree"),
]
TOLERANCES = [0.02, 0.05, 0.10]  # "within 2%, 5%, 10% of the best loss"


def load_run(run_dir: Path, dataset: str) -> pd.DataFrame:
    """One table per run: candidate, loss, disagreement, seconds."""
    evals = pd.read_csv(run_dir / dataset / "outer_fold_0" / "candidate_evaluations.csv")
    times = pd.read_csv(run_dir / "timings.csv")
    times = times[times["phase"] == "selection"]  # only the model-search part
    table = evals[["candidate_id", "family", "risk_mean", "magnitude_disagreement"]].merge(
        times[["candidate_id", "candidate_total_seconds", "stability_total_seconds"]],
        on="candidate_id",
    )
    return table


def replay(table: pd.DataFrame, tol: float) -> dict:
    """What happens if I only check stability for candidates within `tol` of the best loss."""
    best_loss = table["risk_mean"].min()
    cutoff = best_loss * (1 + tol)
    kept = table[table["risk_mean"] <= cutoff]  # these get a stability check
    skipped = table[table["risk_mean"] > cutoff]  # these don't

    # Checking everyone = the full search time I actually measured.
    full_seconds = table["candidate_total_seconds"].sum()
    # Screening = same, minus the stability checks I skipped.
    screened_seconds = full_seconds - skipped["stability_total_seconds"].sum()

    # The pick: lowest disagreement among the kept candidates.
    # (The stable_Xpct rule already only looks at these, so checking everyone picks the same one.)
    pick = kept.sort_values(["magnitude_disagreement", "risk_mean"]).iloc[0]["candidate_id"]
    risk_only_pick = table.sort_values("risk_mean").iloc[0]["candidate_id"]

    return {
        "candidates": len(table),
        "checked": len(kept),
        "skipped": len(skipped),
        "full_seconds": full_seconds,
        "screened_seconds": screened_seconds,
        "saved_pct": 100 * (1 - screened_seconds / full_seconds),
        "pick": pick,
        "pick_is_risk_only": pick == risk_only_pick,
    }


rows = []
for label, explainer, folder in SOURCES:
    for dataset_dir in sorted(p for p in folder.iterdir() if p.is_dir()):
        dataset = dataset_dir.name
        for run_dir in sorted(dataset_dir.glob("rep*")):
            if not (run_dir / "timings.csv").exists():
                continue
            table = load_run(run_dir, dataset)
            for tol in TOLERANCES:
                rows.append({"source": label, "explainer": explainer, "dataset": dataset,
                             "repeat": run_dir.name.split("_")[0], "tolerance_pct": int(tol * 100),
                             **replay(table, tol)})

detail = pd.DataFrame(rows)
OUT.mkdir(parents=True, exist_ok=True)
detail.to_csv(OUT / "screening_detail.csv", index=False)

# One line per source / explainer / dataset / tolerance, using the median over repeats.
summary = (detail.groupby(["source", "explainer", "dataset", "tolerance_pct"], sort=False)
           .agg(repeats=("repeat", "count"), candidates=("candidates", "first"),
                checked=("checked", "first"), full_seconds=("full_seconds", "median"),
                screened_seconds=("screened_seconds", "median"), saved_pct=("saved_pct", "median"),
                pick=("pick", lambda s: s.mode().iloc[0]),
                same_pick_every_repeat=("pick", lambda s: s.nunique() == 1))
           .reset_index())
summary.to_csv(OUT / "screening_summary.csv", index=False)

with open(OUT / "screening_summary.md", "w") as f:
    f.write("# Phase 3 baseline: screen by loss, then check stability\n\n")
    f.write("Medians over repeats. 'Checked' = candidates that got a stability check.\n\n")
    f.write("| Source | Explainer | Dataset | Tolerance | Checked | All checks (s) | Screening (s) | Saved | Pick |\n")
    f.write("| --- | --- | --- | --- | --- | --- | --- | --- | --- |\n")
    for r in summary.itertuples():
        f.write(f"| {r.source} | {r.explainer} | {r.dataset} | {r.tolerance_pct}% | "
                f"{r.checked}/{r.candidates} | {r.full_seconds:,.1f} | {r.screened_seconds:,.1f} | "
                f"{r.saved_pct:.0f}% | {r.pick} |\n")
print(summary.to_string(index=False))
