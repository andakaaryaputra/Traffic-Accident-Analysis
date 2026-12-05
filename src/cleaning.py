"""Modular data cleaning functions with structured audit logging."""

import logging
from typing import Any

import numpy as np
import pandas as pd

from config import NUMERIC_VALID_BOUNDS

logger = logging.getLogger(__name__)

WIND_DIRECTION_MAP: dict[str, str] = {
    "CALM": "Calm",
    "VAR": "Variable",
    "North": "N",
    "South": "S",
    "East": "E",
    "West": "W",
}


def _log_step(
    log_records: list[dict[str, Any]],
    step: str,
    rows_before: int,
    rows_after: int,
    values_modified: int,
    reason: str,
) -> None:
    """Append a structured cleaning step record and emit an info log."""
    log_records.append(
        {
            "step": step,
            "rows_before": rows_before,
            "rows_after": rows_after,
            "rows_removed": rows_before - rows_after,
            "values_modified": values_modified,
            "reason": reason,
        }
    )
    logger.info("%s | rows: %d -> %d | modified: %d", step, rows_before, rows_after, values_modified)


def clean_timestamps(
    df: pd.DataFrame,
    log_records: list[dict[str, Any]],
) -> pd.DataFrame:
    """Parse Start_Time and End_Time to datetime and flag invalid order."""
    out = df.copy()
    rows_before = len(out)
    out["Start_Time"] = pd.to_datetime(out["Start_Time"], format="mixed", errors="coerce")
    out["End_Time"] = pd.to_datetime(out["End_Time"], format="mixed", errors="coerce")

    invalid_order = out["End_Time"] < out["Start_Time"]
    n_invalid = int(invalid_order.sum())
    if n_invalid > 0:
        out.loc[invalid_order, "End_Time"] = pd.NaT

    _log_step(
        log_records,
        step="clean_timestamps",
        rows_before=rows_before,
        rows_after=len(out),
        values_modified=n_invalid,
        reason="Konversi Start_Time/End_Time ke datetime (format='mixed'); End_Time < Start_Time diubah ke NaT.",
    )
    return out


def remove_duplicates(
    df: pd.DataFrame,
    log_records: list[dict[str, Any]],
    id_col: str = "ID",
) -> pd.DataFrame:
    """Drop exact duplicate rows and duplicate ID records if any exist."""
    rows_before = len(df)
    out = df.drop_duplicates()
    if id_col in out.columns:
        out = out.drop_duplicates(subset=[id_col], keep="first")
    out = out.reset_index(drop=True)

    _log_step(
        log_records,
        step="remove_duplicates",
        rows_before=rows_before,
        rows_after=len(out),
        values_modified=0,
        reason="Hapus baris duplikat persis atau ID duplikat untuk menjaga keunikan observasi.",
    )
    return out


def sanitize_numeric_outliers(
    df: pd.DataFrame,
    log_records: list[dict[str, Any]],
    bounds: dict[str, tuple[float, float]] = NUMERIC_VALID_BOUNDS,
) -> pd.DataFrame:
    """Replace physically impossible sensor/weather values with NaN."""
    out = df.copy()
    rows_before = len(out)
    total_replaced = 0

    for col, (low, high) in bounds.items():
        if col not in out.columns:
            continue
        invalid_mask = out[col].notna() & ((out[col] < low) | (out[col] > high))
        n_bad = int(invalid_mask.sum())
        if n_bad > 0:
            out.loc[invalid_mask, col] = np.nan
            total_replaced += n_bad

    _log_step(
        log_records,
        step="sanitize_numeric_outliers",
        rows_before=rows_before,
        rows_after=len(out),
        values_modified=total_replaced,
        reason="Nilai sensor cuaca di luar batas fisik wajar diubah menjadi NaN tanpa menghapus baris.",
    )
    return out


def standardize_categorical_text(
    df: pd.DataFrame,
    log_records: list[dict[str, Any]],
) -> pd.DataFrame:
    """Strip whitespace in string columns and unify Wind_Direction aliases."""
    out = df.copy()
    rows_before = len(out)
    modified = 0

    if "Wind_Direction" in out.columns:
        before_series = out["Wind_Direction"].copy()
        cleaned = out["Wind_Direction"].astype("string").str.strip().replace(WIND_DIRECTION_MAP)
        modified += int((before_series.fillna("<NA>") != cleaned.fillna("<NA>")).sum())
        out["Wind_Direction"] = cleaned.astype(object).where(cleaned.notna(), np.nan)

    for col in ("Weather_Condition", "City", "State", "Timezone", "Sunrise_Sunset"):
        if col in out.columns:
            cleaned_col = out[col].astype("string").str.strip()
            out[col] = cleaned_col.astype(object).where(cleaned_col.notna(), np.nan)

    _log_step(
        log_records,
        step="standardize_categorical_text",
        rows_before=rows_before,
        rows_after=len(out),
        values_modified=modified,
        reason="Standarisasi spasi teks dan penyatuan alias Wind_Direction (CALM->Calm, VAR->Variable, North->N, dll.).",
    )
    return out


def run_cleaning_pipeline(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Execute all cleaning steps in order and return (clean_df, cleaning_log_df)."""
    log_records: list[dict[str, Any]] = []
    cleaned = clean_timestamps(df, log_records)
    cleaned = remove_duplicates(cleaned, log_records)
    cleaned = sanitize_numeric_outliers(cleaned, log_records)
    cleaned = standardize_categorical_text(cleaned, log_records)
    return cleaned, pd.DataFrame(log_records)
