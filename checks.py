"""Consistency checks on the Table_1.xlsx scores of PMC13180939 against the paper's own tables.
None of them needs the generator except check 2, which reuses the recipe in replay.py's comments.
Needs numpy and scipy."""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "tai_chi_scores.csv", encoding="utf-8")))
COLS = ["Stress_Pre", "Stress_Post", "Attention_Pre", "Attention_Post", "Resilience_Pre", "Resilience_Post"]
V = {c: np.array([float(r[c]) for r in rows]) for c in COLS}
TCG, CG = slice(0, 34), slice(34, 68)

# Paper's Table 4 (mean, SD), Table 3 (W, p), Table 5 (F, p-text, eta2p), Table 6 (diff, SE)
T4 = {("Stress", "TCG"): (21.36, 3.72, 16.64, 3.69), ("Stress", "CG"): (21.57, 3.60, 21.73, 4.22),
      ("Attention", "TCG"): (554.74, 55.04, 506.98, 66.32), ("Attention", "CG"): (549.35, 52.84, 532.78, 69.49),
      ("Resilience", "TCG"): (60.74, 6.59, 70.24, 6.00), ("Resilience", "CG"): (62.48, 6.20, 62.03, 8.97)}
T3 = {("Stress", "TCG"): (0.973, 0.559), ("Stress", "CG"): (0.962, 0.279), ("Attention", "TCG"): (0.959, 0.227),
      ("Attention", "CG"): (0.959, 0.229), ("Resilience", "TCG"): (0.989, 0.977), ("Resilience", "CG"): (0.979, 0.735)}
T5 = {"Stress": [(22.29, 0.25), (9.84, 0.13), (31.12, 0.32)], "Attention": [(14.67, 0.18), (4.92, 0.07), (12.88, 0.16)],
      "Resilience": [(40.86, 0.38), (10.73, 0.14), (45.19, 0.41)]}          # time, group, group x time
T6 = {("Stress", "TCG"): (-4.72, 0.99), ("Stress", "CG"): (0.16, 1.02), ("Attention", "TCG"): (-47.76, 13.45),
      ("Attention", "CG"): (-16.57, 13.80), ("Resilience", "TCG"): (9.50, 1.49), ("Resilience", "CG"): (-0.45, 1.54)}
GRP = {"TCG": TCG, "CG": CG}

# unedited draws, same recipe as replay.py
PARAMS = {"Stress_Pre": [(22, 4)] * 2, "Stress_Post": [(17, 4), (21.5, 4)], "Attention_Pre": [(550, 60), (545, 60)],
          "Attention_Post": [(500, 55), (540, 60)], "Resilience_Pre": [(60, 8), (61, 8)], "Resilience_Post": [(70, 8), (62, 8)]}
np.random.seed(42)
G = {c: np.round(np.concatenate([np.random.normal(m, s, 34) for m, s in PARAMS[c]]), 2) for c in COLS}


def desc(a):
    return round(float(a.mean()), 2), round(float(a.std(ddof=1)), 2)


print("1. Table 4 (mean ± SD) recomputed from the spreadsheet")
n_ok = n = 0
for (v, g), t in T4.items():
    got = desc(V[v + "_Pre"][GRP[g]]) + desc(V[v + "_Post"][GRP[g]])
    ok = [abs(a - b) < 1e-9 for a, b in zip(got, t)]
    n_ok += sum(ok); n += 4
    print(f"   {v:10s} {g:3s} data {got}  paper {t}  {'all equal' if all(ok) else 'DIFFERENT'}")
print(f"   {n_ok} of {n} printed means and SDs equal the spreadsheet's.\n")

print("2. The same Table 4 values from the unedited generator draws (rounded to 2 decimals)")
n_ok = 0
for (v, g), t in T4.items():
    got = desc(G[v + "_Pre"][GRP[g]]) + desc(G[v + "_Post"][GRP[g]])
    ok = [abs(a - b) < 1e-9 for a, b in zip(got, t)]
    n_ok += sum(ok)
    if not all(ok):
        print(f"   {v:10s} {g:3s} draws {got}  paper {t}")
print(f"   {n_ok} of {n} printed means and SDs equal the unedited draws'; the other {n - n_ok} differ slightly (by at most 0.07).\n")

print("3. The 13 cells that differ from the rounded draw (published minus rounded draw)")
dev = []
for c in COLS:
    for i in range(68):
        d = round(V[c][i] - G[c][i], 2)
        if abs(d) > 1e-9:
            dev.append((c, i + 1, rows[i]["Group"], V[c][i], G[c][i], d))
            print(f"   {c:16s} row {i + 1:2d} {rows[i]['Group']:3s} published {V[c][i]:7.2f} draw {G[c][i]:7.2f}  diff {d:+.2f}")
whole = [d for *_, d in dev if abs(d - round(d)) < 1e-9]
print(f"   {len(dev)} cells; {len(whole)} are whole-number shifts ({', '.join(f'{d:+.0f}' for d in whole)}),"
      f" {len(dev) - len(whole)} are small ({', '.join(f'{d:+.2f}' for *_, d in dev if abs(d - round(d)) >= 1e-9)}).\n")

print("4. Table 3 Shapiro-Wilk on the baseline scores")
n_ok = 0
for (v, g), (W, p) in T3.items():
    w, pp = stats.shapiro(V[v + "_Pre"][GRP[g]])
    ok = round(w, 3) == W and round(pp, 3) == p
    n_ok += ok
    print(f"   {v:10s} {g:3s} W {w:.3f} p {pp:.3f}  paper W {W} p {p}  {'equal' if ok else 'DIFFERENT'}")
print(f"   {n_ok} of 6 (W, p) pairs equal the paper's.\n")

print("5. Table 5 mixed ANOVA (2 groups x 2 times, F(1,66)) recomputed")
for v in ("Stress", "Attention", "Resilience"):
    pre = np.vstack([V[v + "_Pre"][TCG], V[v + "_Pre"][CG]]); post = np.vstack([V[v + "_Post"][TCG], V[v + "_Post"][CG]])
    ch = post - pre; sm = (pre + post) / 2
    F_group = stats.ttest_ind(sm[0], sm[1]).statistic ** 2
    F_inter = stats.ttest_ind(ch[0], ch[1]).statistic ** 2
    s2 = np.mean([ch[0].var(ddof=1), ch[1].var(ddof=1)])
    F_time = (ch.mean() ** 2) / (s2 / 68)
    (Ft, e1), (Fg, e2), (Fi, e3) = T5[v]
    print(f"   {v:10s} time F {F_time:6.2f} (paper {Ft})   group F {F_group:6.2f} (paper {Fg})   "
          f"group x time F {F_inter:6.2f} (paper {Fi}); eta2p of the recomputed interaction F {F_inter / (F_inter + 66):.2f}")
    print(f"   {'':10s} paper eta2p = F/(F+66): time {Ft / (Ft + 66):.2f} (paper {e1}), group {Fg / (Fg + 66):.2f} ({e2}), "
          f"interaction {Fi / (Fi + 66):.2f} ({e3})")
print()

print("6. Table 6 within-group change (post - pre) and its standard error, recomputed")
for (v, g), (md, se) in T6.items():
    d = V[v + "_Post"][GRP[g]] - V[v + "_Pre"][GRP[g]]
    print(f"   {v:10s} {g:3s} mean change {d.mean():7.2f} (paper {md})   paired SE {d.std(ddof=1) / np.sqrt(34):5.2f} (paper {se})")
print()

print("7. Whole numbers in the score columns")
for c, items in (("Stress_Pre", "PSS-10: 10 items scored 0-4"), ("Stress_Post", "PSS-10"),
                 ("Resilience_Pre", "CD-RISC-25: 25 items scored 0-4"), ("Resilience_Post", "CD-RISC-25")):
    whole = int(np.sum(V[c] == np.round(V[c])))
    print(f"   {c:16s} {whole:2d} of 68 are whole numbers, range {V[c].min():.2f}-{V[c].max():.2f} ({items}; a sum of whole-number items is a whole number)")
print(f"   Attention_Pre/Post: {int(np.sum(V['Attention_Pre'] == np.round(V['Attention_Pre'])))} and "
      f"{int(np.sum(V['Attention_Post'] == np.round(V['Attention_Post'])))} of 68 are whole numbers")
print()

print("8. Layout")
print("   Group:", "".join("T" if r["Group"] == "TCG" else "C" for r in rows))
print("   Participant_ID is", "1..68 in order" if [int(r["Participant_ID"]) for r in rows] == list(range(1, 69)) else "not 1..68")
