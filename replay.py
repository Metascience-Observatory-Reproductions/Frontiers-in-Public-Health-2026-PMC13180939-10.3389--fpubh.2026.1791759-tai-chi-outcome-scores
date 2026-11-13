"""Regenerate the participant-level scores of PMC13180939 (supplementary Table_1.xlsx) from
np.random.seed(42).

Paper: Wang N., Yang Z. "Tai Chi as a public health intervention: effects on stress regulation,
attention, and psychological resilience in adults." Frontiers in Public Health 2026; 14.
https://doi.org/10.3389/fpubh.2026.1791759

Table_1.xlsx (transcribed in tai_chi_scores.csv) has 68 participants (TCG = rows 1-34, CG = rows
35-68) and six score columns. Each of the 408 cells is one consecutive draw of NumPy's legacy
normal generator, rounded to 2 decimals. The columns follow in the order of the sheet, TCG then
CG, and the (mean, SD) of each block is a round number:

    np.random.seed(42)
    for column in [Stress_Pre, Stress_Post, Attention_Pre, Attention_Post, Resilience_Pre, Resilience_Post]:
        for group in [TCG, CG]:
            np.random.normal(mean, sd, 34)

395 of the 408 cells equal the rounded draw. The other 13 are listed in EXCEPTIONS; replay.py
checks that those 13 are the only ones that differ, so the list cannot go stale.

Run:  python replay.py      (needs only numpy; exits non-zero if a claimed cell fails)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
COLUMNS = ["Stress_Pre", "Stress_Post", "Attention_Pre", "Attention_Post", "Resilience_Pre", "Resilience_Post"]
PARAMS = {                      # (mean, sd) for TCG and CG
    "Stress_Pre":      [(22, 4), (22, 4)],
    "Stress_Post":     [(17, 4), (21.5, 4)],
    "Attention_Pre":   [(550, 60), (545, 60)],
    "Attention_Post":  [(500, 55), (540, 60)],
    "Resilience_Pre":  [(60, 8), (61, 8)],
    "Resilience_Post": [(70, 8), (62, 8)],
}
N = 34
np.random.seed(42)
raw = {c: np.concatenate([np.random.normal(m, s, N) for m, s in PARAMS[c]]) for c in COLUMNS}   # draws 0-407
# MATLAB/Octave cannot replay this: it is NumPy's legacy polar normal generator, not MATLAB's.

# Cells (column, 1-based row) whose published value differs from the rounded draw.
EXCEPTIONS = {
    ("Stress_Post", 29), ("Stress_Post", 63),
    ("Attention_Pre", 12), ("Attention_Pre", 48),
    ("Attention_Post", 3), ("Attention_Post", 35), ("Attention_Post", 48), ("Attention_Post", 53),
    ("Resilience_Pre", 33), ("Resilience_Pre", 52),
    ("Resilience_Post", 33), ("Resilience_Post", 49), ("Resilience_Post", 65),
}

# --- compare with the published values -----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "tai_chi_scores.csv", encoding="utf-8")))
assert len(rows) == 68 and [r["Group"] for r in rows] == ["TCG"] * N + ["CG"] * N
out = [{"Participant_ID": r["Participant_ID"], "Group": r["Group"]} for r in rows]
claimed_ok = claimed = 0
bad, stale, per_col = [], [], {}
for c in COLUMNS:
    ok_c = 0
    for i, r in enumerate(rows):
        pub, g = float(r[c]), float(raw[c][i])
        d = pub - g
        out[i][f"{c}_published"] = r[c]
        out[i][f"{c}_generated"] = repr(g)
        out[i][f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
        match = abs(pub - round(g, 2)) < 1e-9          # equals the draw rounded to 2 decimals
        listed = (c, i + 1) in EXCEPTIONS
        if listed:
            if match:
                stale.append((c, i + 1))
            continue
        claimed += 1
        claimed_ok += match
        ok_c += match
        if not match:
            bad.append((c, i + 1, pub, g))
    per_col[c] = ok_c

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in COLUMNS:
    print(f"{c:16s} {per_col[c]:3d} of 68 cells reproduced "
          f"({68 - per_col[c]} listed as not reproduced)")
for c, i, pub, g in bad:
    print(f"MISMATCH {c} row {i}: published {pub} vs generated {g!r}")
for c, i in stale:
    print(f"STALE exception {c} row {i}: it does reproduce")
print(f"\n{claimed_ok} of {claimed} claimed cells reproduced ({len(EXCEPTIONS)} of 408 cells listed as not reproduced).")
sys.exit(0 if claimed_ok == claimed and not stale and len(EXCEPTIONS) == 408 - claimed else 1)
