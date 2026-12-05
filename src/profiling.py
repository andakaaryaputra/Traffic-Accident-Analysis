"""Data profiling and leakage-risk audit utilities for US Accidents."""

import logging

import pandas as pd

from config import LEAKAGE_COLUMNS, NON_INFORMATIVE_OR_BIAS_COLUMNS, TARGET_COL

logger = logging.getLogger(__name__)


def summarize_structure(df: pd.DataFrame) -> dict[str, float | int]:
    """Return basic shape and memory usage metrics for a DataFrame."""
    memory_mb = round(float(df.memory_usage(deep=True).sum()) / (1024**2), 2)
    return {
        "n_rows": int(df.shape[0]),
        "n_cols": int(df.shape[1]),
        "memory_mb": memory_mb,
    }


def build_missing_table(df: pd.DataFrame) -> pd.DataFrame:
    """Compute dtype, missing count, and missing percentage per column."""
    total = len(df)
    missing_count = df.isna().sum()
    missing_pct = (missing_count / total * 100).round(2)
    table = pd.DataFrame(
        {
            "dtype": df.dtypes.astype(str),
            "non_null_count": total - missing_count,
            "missing_count": missing_count,
            "missing_pct": missing_pct,
        }
    )
    table.index.name = "column"
    return table.sort_values(by="missing_count", ascending=False).reset_index()


def count_duplicates(df: pd.DataFrame, id_col: str = "ID") -> dict[str, int]:
    """Count exact duplicate rows and duplicate ID values."""
    exact_dups = int(df.duplicated().sum())
    id_dups = int(df[id_col].duplicated().sum()) if id_col in df.columns else 0
    logger.info("Duplicates: exact_rows=%d, duplicate_ids=%d", exact_dups, id_dups)
    return {"exact_duplicate_rows": exact_dups, "duplicate_ids": id_dups}


def summarize_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Compute descriptive statistics for numeric columns."""
    numeric_df = df.select_dtypes(include=["number"])
    stats = numeric_df.describe().T.round(4)
    stats.index.name = "column"
    return stats.reset_index()


def summarize_categorical(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize unique counts and top frequency for non-numeric columns."""
    cat_cols = df.select_dtypes(exclude=["number"]).columns
    rows: list[dict[str, object]] = []
    total = len(df)
    for col in cat_cols:
        series = df[col].dropna()
        n_unique = int(series.nunique())
        top_val = series.mode().iloc[0] if not series.empty else None
        top_freq = int((series == top_val).sum()) if top_val is not None else 0
        rows.append(
            {
                "column": col,
                "dtype": str(df[col].dtype),
                "n_unique": n_unique,
                "top_value": top_val,
                "top_freq": top_freq,
                "top_pct": round(top_freq / total * 100, 2) if total else 0.0,
            }
        )
    return pd.DataFrame(rows)


def summarize_severity(
    df: pd.DataFrame,
    target_col: str = TARGET_COL,
) -> pd.DataFrame:
    """Compute count and percentage distribution of the target Severity."""
    counts = df[target_col].value_counts().sort_index()
    pcts = (counts / len(df) * 100).round(4)
    return pd.DataFrame({"Severity": counts.index, "count": counts.values, "pct": pcts.values})


def _classify_column_risk(col: str) -> tuple[str, str]:
    """Return (risk_category, reason) for a given column name."""
    if col == TARGET_COL:
        return ("Target", "Variabel target yang diprediksi (Severity 1-4).")
    if col in LEAKAGE_COLUMNS:
        reasons = {
            "End_Time": "Waktu selesai kejadian; hanya diketahui setelah insiden berakhir (bocor durasi/keparahan).",
            "End_Lat": "Koordinat akhir kemacetan; dipengaruhi panjang dampak insiden.",
            "End_Lng": "Koordinat akhir kemacetan; dipengaruhi panjang dampak insiden.",
            "Distance(mi)": "Panjang ruas jalan terdampak; berkorelasi langsung dengan tingkat keparahan.",
            "Description": "Teks laporan bisa memuat informasi dampak, penutupan jalur, atau durasi.",
        }
        return ("Leakage / Post-Event", reasons[col])
    if col in NON_INFORMATIVE_OR_BIAS_COLUMNS:
        reasons = {
            "ID": "Identifier unik baris; tidak memiliki makna prediktif.",
            "Source": "Sumber pelaporan (Source1/2/3); membawa bias cakupan pencatatan, bukan karakteristik kejadian.",
            "Country": "Konstan bernilai 'US' (tidak informatif).",
            "Turning_Loop": "Perlu cek varians; sering konstan False di US Accidents.",
        }
        return ("Non-Informative / Bias", reasons[col])
    if col == "Weather_Timestamp":
        return ("Auxiliary Timestamp", "Waktu pengamatan stasiun cuaca; berguna untuk validasi, bukan fitur langsung.")
    return ("Candidate Feature", "Tersedia saat atau sebelum kejadian tercatat; aman dari leakage langsung.")


def build_leakage_risk_table(df: pd.DataFrame) -> pd.DataFrame:
    """Audit all columns for leakage, post-event availability, and bias risks."""
    records: list[dict[str, str]] = []
    for col in df.columns:
        category, reason = _classify_column_risk(col)
        records.append(
            {
                "column": col,
                "dtype": str(df[col].dtype),
                "risk_category": category,
                "reason": reason,
            }
        )
    return pd.DataFrame(records)
