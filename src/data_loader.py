"""Utilities for chunked reading, reproducible sampling, and distribution checks."""

import logging
from pathlib import Path

import numpy as np
import pandas as pd

from config import CHUNK_SIZE, RANDOM_STATE, SAMPLE_SIZE, TARGET_COL

logger = logging.getLogger(__name__)


def get_full_severity_stats(
    csv_path: Path,
    target_col: str = TARGET_COL,
    chunk_size: int = CHUNK_SIZE,
) -> tuple[int, pd.Series]:
    """Count total rows and target distribution in the full CSV using chunks."""
    total_rows = 0
    counts: pd.Series = pd.Series(dtype="int64")

    for chunk in pd.read_csv(csv_path, usecols=[target_col], chunksize=chunk_size):
        total_rows += len(chunk)
        chunk_counts = chunk[target_col].value_counts()
        counts = counts.add(chunk_counts, fill_value=0).astype("int64")

    logger.info("Scanned %d total rows from %s", total_rows, csv_path.name)
    return total_rows, counts.sort_index()


def generate_sample_indices(
    total_rows: int,
    n_rows: int = SAMPLE_SIZE,
    random_state: int = RANDOM_STATE,
) -> np.ndarray:
    """Generate sorted unique row indices for reproducible random sampling."""
    if n_rows > total_rows:
        raise ValueError(f"Requested {n_rows} rows, but dataset only has {total_rows}.")
    rng = np.random.default_rng(random_state)
    indices = rng.choice(total_rows, size=n_rows, replace=False)
    indices.sort()
    return indices


def load_sample_by_indices(
    csv_path: Path,
    sample_indices: np.ndarray,
    chunk_size: int = CHUNK_SIZE,
) -> pd.DataFrame:
    """Read only rows matching sorted sample_indices from CSV in chunks."""
    sampled_chunks: list[pd.DataFrame] = []
    offset = 0
    ptr = 0
    n_indices = len(sample_indices)

    with pd.read_csv(csv_path, chunksize=chunk_size, low_memory=False) as reader:
        for chunk in reader:
            chunk_end = offset + len(chunk)
            next_ptr = int(np.searchsorted(sample_indices, chunk_end, side="left"))
            if next_ptr > ptr:
                local_idx = sample_indices[ptr:next_ptr] - offset
                sampled_chunks.append(chunk.iloc[local_idx])
                ptr = next_ptr
            offset = chunk_end
            if ptr >= n_indices:
                break

    result = pd.concat(sampled_chunks, ignore_index=True)
    logger.info("Loaded %d sampled rows", len(result))
    return result


def load_or_create_sample(
    raw_csv_path: Path,
    sample_csv_path: Path,
    n_rows: int = SAMPLE_SIZE,
    random_state: int = RANDOM_STATE,
) -> pd.DataFrame:
    """Load existing sample CSV or create and save a reproducible sample."""
    if sample_csv_path.exists():
        logger.info("Loading existing sample from %s", sample_csv_path)
        return pd.read_csv(sample_csv_path, low_memory=False)

    total_rows, _ = get_full_severity_stats(raw_csv_path)
    indices = generate_sample_indices(total_rows, n_rows=n_rows, random_state=random_state)
    sample_df = load_sample_by_indices(raw_csv_path, indices)

    sample_csv_path.parent.mkdir(parents=True, exist_ok=True)
    sample_df.to_csv(sample_csv_path, index=False)
    logger.info("Saved %d sampled rows to %s", len(sample_df), sample_csv_path)
    return sample_df


def compare_severity_distribution(
    full_counts: pd.Series,
    sample_df: pd.DataFrame,
    target_col: str = TARGET_COL,
) -> pd.DataFrame:
    """Compare Severity counts and proportions between full dataset and sample."""
    sample_counts = sample_df[target_col].value_counts().sort_index()
    comparison = pd.DataFrame(
        {
            "full_count": full_counts,
            "full_pct": (full_counts / full_counts.sum() * 100).round(4),
            "sample_count": sample_counts,
            "sample_pct": (sample_counts / sample_counts.sum() * 100).round(4),
        }
    )
    comparison["diff_pct_points"] = (
        comparison["sample_pct"] - comparison["full_pct"]
    ).round(4)
    return comparison
