#!/usr/bin/env python3
"""Statistical and thematic analysis of Ethiopian SME cloud adoption survey data.

Reads ../data/sme_cloud_adoption_survey_clean.csv (n=21, timestamp-free) and
produces descriptive statistics, TOE construct scores, group comparisons,
Pearson correlations, OLS regressions, thematic summaries, and SVG charts
in ./outputs/.
"""

import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "data" / "sme_cloud_adoption_survey_clean.csv"
OUT_DIR = BASE_DIR / "outputs"

LIKERT_MAP = {
    "Strongly Disagree": 1.0,
    "Disagree": 2.0,
    "Neutral": 3.0,
    "Agree": 4.0,
    "Strongly Agree": 5.0,
}

USAGE_ORDINAL = {
    "No, and we have no current plans to adopt them": 0.0,
    "No, but we plan to adopt them": 1.0,
    "Yes, partially": 2.0,
    "Yes, extensively": 3.0,
}

FAMILIARITY_ORDINAL = {
    "Not familiar at all": 1.0,
    "Slightly familiar": 2.0,
    "Somewhat familiar": 3.0,
    "Familiar": 4.0,
    "Very familiar": 5.0,
}

CONSTRUCTS = {
    "TECH_Barrier": [
        "Q_Unreliable_Internet",
        "Q_Electricity_Interruptions",
        "Q_Lack_Tech_Infrastructure",
        "Q_Reliability_Availability_Concerns",
    ],
    "SEC_Barrier": [
        "Q_Unauthorized_Access_Concern",
        "Q_Data_Breaches_Cyberattacks",
        "Q_Provider_Trust_Uncertainty",
        "Q_Data_Privacy_Control_Loss",
    ],
    "FIN_Barrier": [
        "Q_High_Subscription_Costs",
        "Q_Foreign_Currency_Difficulty",
        "Q_Lack_Finance_Clear_Strategy",
    ],
    "ORG_Barrier": [
        "Q_Lack_Technical_Skills",
        "Q_Lack_Awareness_Mgmt_Support",
    ],
    "READINESS_Score": [
        "Q_Has_Tech_Infrastructure",
        "Q_Willing_To_Adopt_If_Addressed",
        "Q_Has_Skills_Mgmt_Support",
        "Q_Benefits_Outweigh_Challenges",
    ],
}


def betacf(a: float, b: float, x: float) -> float:
    """Continued fraction for incomplete beta function (Numerical Recipes)."""
    max_iter = 200
    eps = 3e-7
    fpmin = 1e-30
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def betainc(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta function I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * betacf(a, b, x) / a
    return 1.0 - bt * betacf(b, a, 1.0 - x) / b


def t_pvalue_two_tailed(t_val: float, df: float) -> float:
    """Two-tailed p-value from Student's t distribution."""
    if df <= 0:
        return 1.0
    x = df / (df + t_val * t_val)
    return betainc(df / 2.0, 0.5, x)


def pearson_r(xs: list[float], ys: list[float]) -> tuple[float, float]:
    """Return (r, two-tailed p-value) for two equal-length numeric lists."""
    n = len(xs)
    if n < 3:
        return 0.0, 1.0
    mx = statistics.mean(xs)
    my = statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den_x = math.sqrt(sum((x - mx) ** 2 for x in xs))
    den_y = math.sqrt(sum((y - my) ** 2 for y in ys))
    if den_x == 0 or den_y == 0:
        return 0.0, 1.0
    r = max(-1.0, min(1.0, num / (den_x * den_y)))
    if abs(r) >= 1.0:
        return r, 0.0
    t_stat = r * math.sqrt((n - 2) / (1.0 - r * r))
    return r, t_pvalue_two_tailed(t_stat, n - 2)


def welch_t(g1: list[float], g2: list[float]) -> tuple[float, float, float]:
    """Return (t_stat, df, two-tailed p-value) for Welch's t-test."""
    n1, n2 = len(g1), len(g2)
    m1, m2 = statistics.mean(g1), statistics.mean(g2)
    v1, v2 = statistics.variance(g1), statistics.variance(g2)
    se = math.sqrt(v1 / n1 + v2 / n2)
    if se == 0:
        return 0.0, float(n1 + n2 - 2), 1.0
    t_stat = (m1 - m2) / se
    df = ((v1 / n1 + v2 / n2) ** 2) / (
        ((v1 / n1) ** 2) / (n1 - 1) + ((v2 / n2) ** 2) / (n2 - 1)
    )
    return t_stat, df, t_pvalue_two_tailed(t_stat, df)


def invert_matrix(mat: list[list[float]]) -> list[list[float]]:
    """Invert a square matrix via Gauss-Jordan elimination."""
    n = len(mat)
    aug = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot] = aug[pivot], aug[col]
        div = aug[col][col]
        if abs(div) < 1e-12:
            raise ValueError("Singular matrix in OLS regression")
        aug[col] = [v / div for v in aug[col]]
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                aug[r] = [aug[r][c] - factor * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def ols_regression(X: list[list[float]], y: list[float], names: list[str]) -> dict:
    """Fit OLS regression with intercept and return coefficients, SE, t, p, R2."""
    n = len(y)
    Xd = [[1.0] + row for row in X]
    k = len(Xd[0])
    XtX = [[sum(Xd[i][a] * Xd[i][b] for i in range(n)) for b in range(k)] for a in range(k)]
    Xty = [sum(Xd[i][a] * y[i] for i in range(n)) for a in range(k)]
    inv_XtX = invert_matrix(XtX)
    beta = [sum(inv_XtX[a][b] * Xty[b] for b in range(k)) for a in range(k)]
    y_hat = [sum(Xd[i][a] * beta[a] for a in range(k)) for i in range(n)]
    ss_res = sum((y[i] - y_hat[i]) ** 2 for i in range(n))
    y_mean = statistics.mean(y)
    ss_tot = sum((yi - y_mean) ** 2 for yi in y)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / (n - k)
    df = n - k
    mse = ss_res / df
    full_names = ["Intercept"] + names
    terms = []
    for idx, name in enumerate(full_names):
        se = math.sqrt(max(0.0, mse * inv_XtX[idx][idx]))
        t_val = beta[idx] / se if se > 0 else 0.0
        p_val = t_pvalue_two_tailed(t_val, df)
        terms.append({
            "term": name,
            "beta": round(beta[idx], 4),
            "se": round(se, 4),
            "t": round(t_val, 3),
            "p": round(p_val, 4),
        })
    return {
        "n": n,
        "df_residual": df,
        "r2": round(r2, 4),
        "adj_r2": round(adj_r2, 4),
        "terms": terms,
    }


def cronbach_alpha(rows: list[dict], cols: list[str]) -> tuple[float, int]:
    """Compute Cronbach's alpha on complete cases for the given Likert columns."""
    complete = [
        [LIKERT_MAP[r[c]] for c in cols]
        for r in rows
        if all(r[c] in LIKERT_MAP for c in cols)
    ]
    k = len(cols)
    if k < 2 or len(complete) < 2:
        return 0.0, len(complete)
    item_vars = [statistics.variance([row[j] for row in complete]) for j in range(k)]
    totals = [sum(row) for row in complete]
    total_var = statistics.variance(totals)
    if total_var == 0:
        return 0.0, len(complete)
    alpha = (k / (k - 1.0)) * (1.0 - sum(item_vars) / total_var)
    return round(alpha, 3), len(complete)


def load_data() -> list[dict]:
    with DATA_PATH.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count_frequencies(rows: list[dict], col: str) -> list[dict]:
    n = len(rows)
    counts = Counter(r[col].strip() for r in rows)
    return [
        {"category": k, "count": v, "pct": round(100.0 * v / n, 1)}
        for k, v in counts.most_common()
    ]


def compute_likert_items(rows: list[dict]) -> list[dict]:
    items = [c for c in rows[0].keys() if c.startswith("Q_")]
    results = []
    for col in items:
        vals = [LIKERT_MAP[r[col]] for r in rows if r[col] in LIKERT_MAP]
        not_sure = sum(1 for r in rows if r[col] == "Not Sure")
        agree_cnt = sum(1 for v in vals if v >= 4.0)
        disagree_cnt = sum(1 for v in vals if v <= 2.0)
        neutral_cnt = sum(1 for v in vals if v == 3.0)
        results.append({
            "item": col,
            "n_valid": len(vals),
            "n_not_sure": not_sure,
            "mean": round(statistics.mean(vals), 2),
            "sd": round(statistics.stdev(vals), 2),
            "median": round(statistics.median(vals), 2),
            "agree_pct": round(100.0 * agree_cnt / len(vals), 1),
            "neutral_pct": round(100.0 * neutral_cnt / len(vals), 1),
            "disagree_pct": round(100.0 * disagree_cnt / len(vals), 1),
        })
    return results


def enrich_rows_with_constructs(rows: list[dict]) -> list[dict]:
    enriched = []
    for r in rows:
        rec = dict(r)
        for cname, cols in CONSTRUCTS.items():
            vals = [LIKERT_MAP[r[c]] for c in cols if r[c] in LIKERT_MAP]
            rec[cname] = statistics.mean(vals) if vals else float("nan")
        barrier_cols = (
            CONSTRUCTS["TECH_Barrier"]
            + CONSTRUCTS["SEC_Barrier"]
            + CONSTRUCTS["FIN_Barrier"]
            + CONSTRUCTS["ORG_Barrier"]
        )
        b_vals = [LIKERT_MAP[r[c]] for c in barrier_cols if r[c] in LIKERT_MAP]
        rec["Overall_Barrier"] = statistics.mean(b_vals)
        rec["Adoption_Ordinal"] = USAGE_ORDINAL[r["Cloud_Usage_Status"]]
        rec["Adoption_Binary"] = 1.0 if r["Cloud_Usage_Status"].startswith("Yes") else 0.0
        rec["Familiarity_Ordinal"] = FAMILIARITY_ORDINAL[r["Cloud_Familiarity"]]
        enriched.append(rec)
    return enriched


def categorize_recommendations(rows: list[dict]) -> list[dict]:
    theme_rules = [
        ("Awareness, Training & Experience Sharing", ["awareness", "training", "experiance", "experience", "case studies", "success stories", "skills", "free trial", "helper"]),
        ("Local Cloud Providers & Affordable Pricing", ["local", "cheap", "affordable", "pay-as-you-go", "birr", "payment", "incentives", "pilots"]),
        ("Infrastructure (Internet & Power)", ["internet", "power", "infrastructure", "infarstracture", "basics"]),
        ("Security & Data Protection Regulation", ["secure", "security", "data protection", "trusted", "backups", "safe"]),
        ("Government & Management Support", ["government", "managers", "budgets", "support"]),
        ("Local-Language Support", ["amharic", "afaan oromo", "somali", "local-language"]),
    ]
    summary = []
    for theme, keywords in theme_rules:
        matched = []
        for r in rows:
            txt = r["Recommended_Actions"].lower()
            if any(kw in txt for kw in keywords):
                matched.append(r["Respondent_ID"])
        summary.append({
            "theme": theme,
            "count": len(matched),
            "pct_of_respondents": round(100.0 * len(matched) / len(rows), 1),
            "respondents": matched,
        })
    summary.sort(key=lambda x: x["count"], reverse=True)
    return summary


def svg_horizontal_bar(title: str, subtitle: str, labels: list[str], values: list[float], max_val: float, value_fmt: str, color: str, out_path: Path) -> None:
    width = 760
    left_pad = 260
    right_pad = 90
    top_pad = 72
    row_h = 38
    bar_h = 22
    height = top_pad + len(labels) * row_h + 30
    plot_w = width - left_pad - right_pad

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="24" y="30" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#111827">{title}</text>',
        f'<text x="24" y="50" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">{subtitle}</text>',
    ]
    for i, (lbl, val) in enumerate(zip(labels, values)):
        y = top_pad + i * row_h
        bw = (val / max_val) * plot_w if max_val > 0 else 0
        lines.append(f'<text x="{left_pad - 12}" y="{y + 16}" text-anchor="end" font-family="Arial, sans-serif" font-size="12" fill="#1f2937">{lbl}</text>')
        lines.append(f'<rect x="{left_pad}" y="{y}" width="{plot_w}" height="{bar_h}" rx="4" fill="#f3f4f6"/>')
        lines.append(f'<rect x="{left_pad}" y="{y}" width="{bw:.1f}" height="{bar_h}" rx="4" fill="{color}"/>')
        lines.append(f'<text x="{left_pad + bw + 8:.1f}" y="{y + 16}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#111827">{value_fmt.format(val)}</text>')
    lines.append("</svg>")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def svg_scatter_readiness(enriched: list[dict], out_path: Path) -> None:
    width, height = 680, 420
    pad_l, pad_r, pad_t, pad_b = 70, 40, 65, 60
    pw = width - pad_l - pad_r
    ph = height - pad_t - pad_b
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="24" y="28" font-family="Arial, sans-serif" font-size="17" font-weight="bold" fill="#111827">Overall TOE Barrier Score vs. Cloud Readiness Score (n = 21)</text>',
        '<text x="24" y="46" font-family="Arial, sans-serif" font-size="12" fill="#4b5563">Blue = Current Adopters (Extensive/Partial) | Orange = Non-Adopters (Planning/No Plan)</text>',
        f'<line x1="{pad_l}" y1="{pad_t + ph}" x2="{pad_l + pw}" y2="{pad_t + ph}" stroke="#9ca3af" stroke-width="1.5"/>',
        f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + ph}" stroke="#9ca3af" stroke-width="1.5"/>',
    ]
    for tick in [1, 2, 3, 4, 5]:
        tx = pad_l + ((tick - 1) / 4.0) * pw
        ty = pad_t + ph - ((tick - 1) / 4.0) * ph
        lines.append(f'<text x="{tx:.1f}" y="{pad_t + ph + 18}" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5563">{tick}</text>')
        lines.append(f'<text x="{pad_l - 12}" y="{ty + 4:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="11" fill="#4b5563">{tick}</text>')
    lines.append(f'<text x="{pad_l + pw / 2:.1f}" y="{height - 14}" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">Overall Barrier Score (1–5)</text>')
    lines.append(f'<text x="20" y="{pad_t + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 20 {pad_t + ph / 2:.1f})" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1f2937">Readiness &amp; Outlook Score (1–5)</text>')

    for r in enriched:
        bx = pad_l + ((r["Overall_Barrier"] - 1.0) / 4.0) * pw
        by = pad_t + ph - ((r["READINESS_Score"] - 1.0) / 4.0) * ph
        col = "#2563eb" if r["Adoption_Binary"] == 1.0 else "#ea580c"
        lines.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="6" fill="{col}" fill-opacity="0.85" stroke="#ffffff" stroke-width="1.2"/>')
        lines.append(f'<text x="{bx + 8:.1f}" y="{by + 4:.1f}" font-family="Arial, sans-serif" font-size="10" fill="#374151">{r["Respondent_ID"]}</text>')
    lines.append("</svg>")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = load_data()
    enriched = enrich_rows_with_constructs(rows)
    n = len(rows)

    # 1. Sample demographics & cloud usage
    profile = {
        "n": n,
        "location": count_frequencies(rows, "Location"),
        "sector": count_frequencies(rows, "Sector"),
        "employees": count_frequencies(rows, "Employees"),
        "operating_years": count_frequencies(rows, "Operating_Years"),
        "dedicated_it": count_frequencies(rows, "Dedicated_IT"),
        "cloud_familiarity": count_frequencies(rows, "Cloud_Familiarity"),
        "cloud_usage_status": count_frequencies(rows, "Cloud_Usage_Status"),
        "main_reason": count_frequencies(rows, "Main_Reason_For_Cloud"),
        "biggest_challenge": count_frequencies(rows, "Biggest_Challenge"),
    }

    svc_counter: Counter[str] = Counter()
    for r in rows:
        for part in r["Cloud_Services_Used_Or_Considered"].split(";"):
            p = part.strip()
            if p:
                svc_counter[p] += 1
    profile["cloud_services_multiselect"] = [
        {"service": k, "count": v, "pct_of_firms": round(100.0 * v / n, 1)}
        for k, v in svc_counter.most_common()
    ]

    # 2. Item-level Likert stats
    likert_items = compute_likert_items(rows)

    # 3. Construct summary + group comparisons (Adopters vs Non-Adopters)
    adopters = [r for r in enriched if r["Adoption_Binary"] == 1.0]
    non_adopters = [r for r in enriched if r["Adoption_Binary"] == 0.0]

    construct_summary = []
    for cname in ["TECH_Barrier", "SEC_Barrier", "FIN_Barrier", "ORG_Barrier", "Overall_Barrier", "READINESS_Score"]:
        all_vals = [r[cname] for r in enriched if not math.isnan(r[cname])]
        ad_vals = [r[cname] for r in adopters if not math.isnan(r[cname])]
        na_vals = [r[cname] for r in non_adopters if not math.isnan(r[cname])]
        t_stat, df, p_val = welch_t(ad_vals, na_vals)
        alpha_val, alpha_n = (
            cronbach_alpha(rows, CONSTRUCTS[cname]) if cname in CONSTRUCTS else (None, None)
        )
        construct_summary.append({
            "construct": cname,
            "n_valid": len(all_vals),
            "cronbach_alpha": alpha_val,
            "alpha_n": alpha_n,
            "mean": round(statistics.mean(all_vals), 2),
            "sd": round(statistics.stdev(all_vals), 2),
            "adopters_n": len(ad_vals),
            "adopters_mean": round(statistics.mean(ad_vals), 2),
            "adopters_sd": round(statistics.stdev(ad_vals), 2),
            "non_adopters_n": len(na_vals),
            "non_adopters_mean": round(statistics.mean(na_vals), 2),
            "non_adopters_sd": round(statistics.stdev(na_vals), 2),
            "welch_t": round(t_stat, 3),
            "df": round(df, 1),
            "p_value": round(p_val, 4),
        })

    # 3b. Subgroup comparisons (ICT vs Non-ICT; In-house IT vs No In-house IT)
    ict = [r for r in enriched if r["Sector"] == "Information Technology / ICT"]
    non_ict = [r for r in enriched if r["Sector"] != "Information Technology / ICT"]
    inhouse_it = [r for r in enriched if r["Dedicated_IT"].startswith("Yes")]
    no_inhouse_it = [r for r in enriched if not r["Dedicated_IT"].startswith("Yes")]

    def subgroup_stats(label: str, grp: list[dict]) -> dict:
        ad_rate = 100.0 * sum(r["Adoption_Binary"] for r in grp) / len(grp)
        return {
            "group": label,
            "n": len(grp),
            "adoption_rate_pct": round(ad_rate, 1),
            "overall_barrier_mean": round(statistics.mean(r["Overall_Barrier"] for r in grp), 2),
            "readiness_mean": round(statistics.mean(r["READINESS_Score"] for r in grp), 2),
        }

    subgroups = [
        subgroup_stats("ICT Sector", ict),
        subgroup_stats("Non-ICT Sectors", non_ict),
        subgroup_stats("In-house IT Staff/Dept", inhouse_it),
        subgroup_stats("Outsourced / No Specialized IT", no_inhouse_it),
    ]

    # 4. Correlations with Readiness and Adoption
    correlations = []
    predictors = ["TECH_Barrier", "SEC_Barrier", "FIN_Barrier", "ORG_Barrier", "Overall_Barrier", "Familiarity_Ordinal"]
    for pred in predictors:
        valid_r = [r for r in enriched if not math.isnan(r[pred]) and not math.isnan(r["READINESS_Score"])]
        r_read, p_read = pearson_r([r[pred] for r in valid_r], [r["READINESS_Score"] for r in valid_r])
        valid_a = [r for r in enriched if not math.isnan(r[pred])]
        r_adop, p_adop = pearson_r([r[pred] for r in valid_a], [r["Adoption_Ordinal"] for r in valid_a])
        correlations.append({
            "predictor": pred,
            "n_valid": len(valid_a),
            "r_with_readiness": round(r_read, 3),
            "p_readiness": round(p_read, 4),
            "r_with_adoption_ordinal": round(r_adop, 3),
            "p_adoption": round(p_adop, 4),
        })

    # 5. OLS regressions (listwise complete cases)
    toe_names = ["TECH_Barrier", "SEC_Barrier", "FIN_Barrier", "ORG_Barrier"]
    complete_read = [r for r in enriched if all(not math.isnan(r[c]) for c in toe_names + ["READINESS_Score"])]
    X_toe = [[r[c] for c in toe_names] for r in complete_read]
    reg_readiness = ols_regression(X_toe, [r["READINESS_Score"] for r in complete_read], toe_names)

    toe_fam_names = toe_names + ["Familiarity_Ordinal"]
    complete_adop = [r for r in enriched if all(not math.isnan(r[c]) for c in toe_fam_names)]
    X_toe_fam = [[r[c] for c in toe_fam_names] for r in complete_adop]
    reg_adoption = ols_regression(X_toe_fam, [r["Adoption_Ordinal"] for r in complete_adop], toe_fam_names)

    # 6. Thematic coding of recommendations
    rec_themes = categorize_recommendations(rows)

    output = {
        "profile": profile,
        "group_sizes": {"adopters": len(adopters), "non_adopters": len(non_adopters)},
        "construct_summary": construct_summary,
        "subgroups": subgroups,
        "likert_items": likert_items,
        "correlations": correlations,
        "ols_readiness_model": reg_readiness,
        "ols_adoption_model": reg_adoption,
        "recommendation_themes": rec_themes,
    }

    (OUT_DIR / "analysis_summary.json").write_text(json.dumps(output, indent=2), encoding="utf-8")

    # Generate SVG charts
    svg_horizontal_bar(
        "Current Cloud Adoption Status Among Ethiopian SMEs (n = 21)",
        "Share of surveyed SMEs by adoption stage",
        [d["category"] for d in profile["cloud_usage_status"]],
        [float(d["count"]) for d in profile["cloud_usage_status"]],
        max(float(d["count"]) for d in profile["cloud_usage_status"]),
        "{:.0f} firms",
        "#2563eb",
        OUT_DIR / "adoption_status.svg",
    )
    barriers_only = [c for c in construct_summary if c["construct"].endswith("_Barrier") and c["construct"] != "Overall_Barrier"]
    barriers_only.sort(key=lambda x: x["mean"], reverse=True)
    svg_horizontal_bar(
        "Mean TOE Barrier Scores (1 = Strongly Disagree, 5 = Strongly Agree)",
        "Composite construct means across n = 21 Ethiopian SMEs",
        [b["construct"].replace("_", " ") for b in barriers_only],
        [b["mean"] for b in barriers_only],
        5.0,
        "{:.2f}",
        "#dc2626",
        OUT_DIR / "toe_barriers_mean.svg",
    )
    svg_horizontal_bar(
        "Biggest Challenge Preventing Cloud Adoption (n = 21)",
        "Primary barrier selected by each SME respondent",
        [d["category"] for d in profile["biggest_challenge"]],
        [float(d["count"]) for d in profile["biggest_challenge"]],
        max(float(d["count"]) for d in profile["biggest_challenge"]),
        "{:.0f}",
        "#0d9488",
        OUT_DIR / "biggest_challenge.svg",
    )
    svg_scatter_readiness(enriched, OUT_DIR / "readiness_vs_barriers.svg")

    # Write concise Markdown summary
    md_lines = [
        "# Survey Statistical & Thematic Analysis Summary",
        "",
        f"**Sample Size:** $n = {n}$ SMEs (`Adopters = {len(adopters)}`, `Non-Adopters = {len(non_adopters)}`)",
        "",
        "## Construct Summary & Group Comparison",
        "",
        "| Construct | Overall Mean (SD) | Adopters Mean (SD) | Non-Adopters Mean (SD) | Welch's $t$ | $p$-value |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for c in construct_summary:
        md_lines.append(
            f"| {c['construct']} | {c['mean']:.2f} ({c['sd']:.2f}) | {c['adopters_mean']:.2f} ({c['adopters_sd']:.2f}) | {c['non_adopters_mean']:.2f} ({c['non_adopters_sd']:.2f}) | {c['welch_t']:.3f} | {c['p_value']:.4f} |"
        )
    md_lines.extend([
        "",
        "## Correlations with Readiness & Adoption",
        "",
        "| Predictor | $r$ (Readiness) | $p$ (Readiness) | $r$ (Adoption Ordinal) | $p$ (Adoption) |",
        "|---|---:|---:|---:|---:|",
    ])
    for cr in correlations:
        md_lines.append(
            f"| {cr['predictor']} | {cr['r_with_readiness']:.3f} | {cr['p_readiness']:.4f} | {cr['r_with_adoption_ordinal']:.3f} | {cr['p_adoption']:.4f} |"
        )
    (OUT_DIR / "analysis_summary.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print("Analysis complete. Outputs written to", OUT_DIR)


if __name__ == "__main__":
    main()
