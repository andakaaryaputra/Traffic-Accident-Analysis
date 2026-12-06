"""Geographic, weather, and road-condition association analysis utilities."""

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, kruskal

from config import (
    GEO_MAP_SAMPLE_SIZE,
    RANDOM_STATE,
    ROAD_FEATURE_COLS,
    TARGET_COL,
    WEATHER_NUMERIC_COLS,
)


def top_locations(df: pd.DataFrame, col: str, top_n: int = 10) -> pd.DataFrame:
    """Return Top N locations by accident count and percentage."""
    counts = df[col].value_counts().head(top_n)
    pcts = (counts / len(df) * 100).round(2)
    return pd.DataFrame({col: counts.index, "count": counts.values, "pct": pcts.values})


def sample_geo_points(
    df: pd.DataFrame,
    n_points: int = GEO_MAP_SAMPLE_SIZE,
    random_state: int = RANDOM_STATE,
) -> pd.DataFrame:
    """Return a reproducible coordinate subsample for geographic scatter plotting."""
    cols = ["Start_Lat", "Start_Lng", TARGET_COL]
    valid = df[cols].dropna()
    n_take = min(n_points, len(valid))
    return valid.sample(n=n_take, random_state=random_state).reset_index(drop=True)


def chi_square_test(
    df: pd.DataFrame,
    group_col: str,
    target_col: str = TARGET_COL,
) -> dict[str, float | int | str]:
    """Run Chi-square test of independence and compute Cramer's V."""
    ct = pd.crosstab(df[group_col], df[target_col])
    chi2, p_val, dof, _ = chi2_contingency(ct)
    n = int(ct.values.sum())
    min_dim = min(ct.shape) - 1
    cramers_v = float(np.sqrt(chi2 / (n * min_dim))) if n > 0 and min_dim > 0 else 0.0
    return {
        "feature": group_col,
        "chi2": round(float(chi2), 2),
        "p_value": float(p_val),
        "dof": int(dof),
        "cramers_v": round(cramers_v, 4),
    }


def kruskal_weather_by_severity(
    df: pd.DataFrame,
    numeric_cols: tuple[str, ...] = WEATHER_NUMERIC_COLS,
    target_col: str = TARGET_COL,
) -> pd.DataFrame:
    """Run Kruskal-Wallis H-test and report medians per Severity level."""
    rows: list[dict[str, float | str]] = []
    levels = sorted(df[target_col].dropna().unique())

    for col in numeric_cols:
        groups = [df.loc[df[target_col] == lvl, col].dropna().values for lvl in levels]
        groups = [g for g in groups if len(g) > 0]
        if len(groups) < 2:
            continue
        stat, p_val = kruskal(*groups)
        record: dict[str, float | str] = {
            "feature": col,
            "kruskal_H": round(float(stat), 2),
            "p_value": float(p_val),
        }
        for lvl in levels:
            med = df.loc[df[target_col] == lvl, col].median()
            record[f"median_sev_{int(lvl)}"] = round(float(med), 4) if pd.notna(med) else float("nan")
        rows.append(record)

    return pd.DataFrame(rows)


def summarize_road_features(
    df: pd.DataFrame,
    road_cols: tuple[str, ...] = ROAD_FEATURE_COLS,
    target_col: str = TARGET_COL,
) -> pd.DataFrame:
    """Compare high-severity (3+4) share and Chi-square association across road features."""
    rows: list[dict[str, float | int | str]] = []
    high_sev = df[target_col].isin([3, 4])

    for col in road_cols:
        if col not in df.columns:
            continue
        flag = df[col].fillna(False).astype(bool)
        true_count = int(flag.sum())
        pct_high_true = round(float(high_sev[flag].mean() * 100), 2) if true_count else 0.0
        pct_high_false = round(float(high_sev[~flag].mean() * 100), 2) if (~flag).sum() else 0.0
        chi_res = chi_square_test(df, col, target_col=target_col)
        rows.append(
            {
                "road_feature": col,
                "true_count": true_count,
                "true_pct": round(true_count / len(df) * 100, 2),
                "high_sev_pct_true": pct_high_true,
                "high_sev_pct_false": pct_high_false,
                "diff_pp": round(pct_high_true - pct_high_false, 2),
                "chi2": chi_res["chi2"],
                "p_value": chi_res["p_value"],
                "cramers_v": chi_res["cramers_v"],
            }
        )

    return pd.DataFrame(rows).sort_values("cramers_v", ascending=False).reset_index(drop=True)
