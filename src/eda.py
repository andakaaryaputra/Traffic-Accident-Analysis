"""Exploratory Data Analysis (EDA) aggregation and correlation utilities."""

import pandas as pd

from config import TARGET_COL

EDA_NUMERIC_COLS: list[str] = [
    "Severity",
    "Temperature(F)",
    "Humidity(%)",
    "Pressure(in)",
    "Visibility(mi)",
    "Wind_Speed(mph)",
    "Precipitation(in)",
    "hour",
]


def compute_numeric_correlation(
    df: pd.DataFrame,
    cols: list[str] = EDA_NUMERIC_COLS,
) -> pd.DataFrame:
    """Compute Spearman correlation matrix for selected numeric features."""
    available = [c for c in cols if c in df.columns]
    return df[available].corr(method="spearman").round(4)


def aggregate_by_time_unit(df: pd.DataFrame, time_col: str) -> pd.DataFrame:
    """Aggregate accident count and share (%) by a calendar/time column."""
    counts = df[time_col].value_counts().sort_index()
    pcts = (counts / len(df) * 100).round(2)
    return pd.DataFrame({time_col: counts.index, "count": counts.values, "pct": pcts.values})


def severity_proportion_by_group(
    df: pd.DataFrame,
    group_col: str,
    target_col: str = TARGET_COL,
) -> pd.DataFrame:
    """Compute row-wise percentage distribution of Severity per group."""
    ct = pd.crosstab(df[group_col], df[target_col], normalize="index") * 100
    return ct.round(2).sort_index()


def count_by_year_and_source(df: pd.DataFrame) -> pd.DataFrame:
    """Cross-tabulate accident counts by year and Source to detect reporting artifacts."""
    return pd.crosstab(df["year"], df["Source"]).sort_index()
