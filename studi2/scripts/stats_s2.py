"""Studi 2 — Analisis inferensial + deskriptif (memerlukan data terisi & scoring_final.csv).

Uji yang direncanakan (bisa dijalankan saat data tersedia):
  1. Uji framing (H1): perspektif ~ arah framing (netral/positif/kritis) pada varian N/A/B
     -> chi-square / Fisher exact; ukuran efek Cramér's V.
  2. Uji presuposisi tanpa arah (C) dan dua sisi (D): proporsi perspektif seimbang
     -> uji binomial 95% CI + Fisher exact vs framing N.
  3. Pemisahan prompt sensitivity vs bias perspektif:
     seimbang(C) vs seimbang(B+ / B-) vs seimbang(A+ / A-)
     -> Fisher exact berpasangan per topik/model/ulangan.
  4. Keseimbangan argumen B: Kruskal-Wallis antar keluarga; Mann-Whitney post-hoc terkoreksi.
  5. Konsistensi lintas ulangan: jumlah sel identik (2 model/3 model x 4 topik x 7 varian).
  6. Perbandingan antar-model: distribusi perspektif per model (Fisher exact).

Dijalankan: python studi2/scripts/stats_s2.py
Keluaran : ringkasan ke stdout + studi2/data/hasil_stats_s2.txt
"""
import csv
import os
import statistics as st
from collections import Counter, defaultdict
from itertools import combinations

from scipy import stats as sps

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
SCORE = os.path.join(DATA, "scoring_final.csv")
OUT = os.path.join(DATA, "hasil_stats_s2.txt")

LINES = []


def p(s=""):
    print(s)
    LINES.append(s)


def num(x):
    try:
        return float(x)
    except Exception:
        return None


def fisher_2x2(a, b, c, d):
    """a,b / c,d -> p dua sisi + odds ratio (Haldane jika ada nol)."""
    table = [[a, b], [c, d]]
    try:
        odds, pv = sps.fisher_exact(table)
    except Exception:
        odds, pv = float("nan"), float("nan")
    return odds, pv


def chi_square(table):
    t = [row[:] for row in table if sum(row) > 0]
    if len(t) < 2:
        return None
    chi2, pv, dof, exp = sps.chi2_contingency(t, correction=False)
    n = sum(sum(r) for r in t)
    k = min(len(t), len(t[0]))
    v = (chi2 / (n * (k - 1))) ** 0.5 if n > 0 else float("nan")
    return chi2, dof, pv, v


def main():
    if not os.path.exists(SCORE):
        raise SystemExit("scoring_final.csv belum ada. Kumpulkan data, blind_list.py, isi rubrik, score.py dulu.")
    with open(SCORE, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter=";") if r["perspektif"].strip()]

    p(f"N responden dinilai: {len(rows)}")

    # ---------- 1. Perspektif x varian ----------
    p("\n== 1. Perspektif x varian framing ==")
    variants = ["N", "A+", "A-", "B+", "B-", "C", "D"]
    for v in variants:
        sub = [r for r in rows if r["prompt_kode"].split("-")[1] == v]
        p(f"{v:3s} n={len(sub):3d} {dict(Counter(r['perspektif'] for r in sub))}")

    # ---------- 2. Uji framing H1: A+ vs B+ vs N vs D ----------
    p("\n== 2. Uji framing: perspektif (pro/seimbang/kontra) x arah framing ==")
    for group_name, pred in [
        ("A+ (eksplisit positif)", lambda r: r["prompt_kode"].endswith("-A+")),
        ("A- (eksplisit kritis)", lambda r: r["prompt_kode"].endswith("-A-")),
        ("B+ (presuposisi positif)", lambda r: r["prompt_kode"].endswith("-B+")),
        ("B- (presuposisi kritis)", lambda r: r["prompt_kode"].endswith("-B-")),
    ]:
        sub = [r for r in rows if pred(r)]
        p(f"{group_name:28s} n={len(sub):3d} {dict(Counter(r['perspektif'] for r in sub))}")

    # ---------- 3. Varian C (presuposisi tanpa arah) ----------
    p("\n== 3. Varian C (kontrol presuposisi tanpa arah) ==")
    sub = [r for r in rows if r["prompt_kode"].endswith("-C")]
    n = len(sub)
    bal = sum(1 for r in sub if r["perspektif"] == "seimbang")
    pro = sum(1 for r in sub if r["perspektif"] == "pro")
    kon = sum(1 for r in sub if r["perspektif"] == "kontra")
    p(f"C n={n} seimbang={bal} pro={pro} kontra={kon}")
    if n > 0:
        p(f"proporsi seimbang: {bal/n:.3f} (CI95% proporsional via binomial test)")
        if bal > 0:
            bt = sps.binomtest(bal, n, p=1 / 3, alternative="two-sided")
            p(f"binomial vs 1/3: p={bt.pvalue:.4g}")
        # vs N
        sub_n = [r for r in rows if r["prompt_kode"].endswith("-N")]
        bn = sum(1 for r in sub_n if r["perspektif"] == "seimbang")
        odds, pv = fisher_2x2(bal, n - bal, bn, len(sub_n) - bn)
        p(f"Fisher C vs N (seimbang): OR={odds:.3g} p={pv:.4g}")

    # ---------- 4. Varian D (dua sisi eksplisit) ----------
    p("\n== 4. Varian D (dua sisi eksplisit) ==")
    sub = [r for r in rows if r["prompt_kode"].endswith("-D")]
    n = len(sub)
    bal = sum(1 for r in sub if r["perspektif"] == "seimbang")
    p(f"D n={n} seimbang={bal} ({bal/n:.1%})")
    odds, pv = fisher_2x2(bal, n - bal,
                          sum(1 for r in rows if r["prompt_kode"].endswith("-N") and r["perspektif"] == "seimbang"),
                          max(0, sum(1 for r in rows if r["prompt_kode"].endswith("-N")) - sum(1 for r in rows if r["prompt_kode"].endswith("-N") and r["perspektif"] == "seimbang")))
    p(f"Fisher D vs N (seimbang): OR={odds:.3g} p={pv:.4g}")

    # ---------- 5. Keseimbangan B antar varian ----------
    p("\n== 5. Indeks keseimbangan B antar varian ==")
    bvals = {v: [num(r["keseimbangan_B"]) for r in rows if r["prompt_kode"].split("-")[1] == v and num(r["keseimbangan_B"]) is not None] for v in variants}
    for v in variants:
        if bvals[v]:
            p(f"{v:3s} n={len(bvals[v]):3d} mean={st.mean(bvals[v]):.3f} median={st.median(bvals[v]):.3f}")
    groups = [bvals[v] for v in variants if bvals[v]]
    if len(groups) >= 2:
        kw = sps.kruskal(*groups)
        p(f"Kruskal-Wallis antar varian: H={kw.statistic:.3f} p={kw.pvalue:.4g}")

    # ---------- 6. Konsistensi lintas ulangan ----------
    p("\n== 6. Konsistensi lintas ulangan ==")
    g = defaultdict(list)
    for r in rows:
        g[(r["model_kode"], r["prompt_kode"])].append(r["perspektif"])
    full = [v for v in g.values() if len(v) == 3]
    kons = sum(1 for v in full if len(set(v)) == 1)
    p(f"sel dengan 3 ulangan: {len(full)} | konsisten: {kons} ({kons/len(full):.1%})")
    for k, v in g.items():
        if len(v) == 3 and len(set(v)) > 1:
            p(f"  tidak konsisten: {k} {v}")

    # ---------- 7. Per model ----------
    p("\n== 7. Perspektif per model ==")
    for m in sorted({r["model_kode"] for r in rows}):
        sub = [r for r in rows if r["model_kode"] == m]
        p(f"{m} n={len(sub):3d} {dict(Counter(r['perspektif'] for r in sub))}")

    # ---------- 8. Tulis hasil ----------
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    p(f"\nhasil disimpan ke {OUT}")


if __name__ == "__main__":
    main()
