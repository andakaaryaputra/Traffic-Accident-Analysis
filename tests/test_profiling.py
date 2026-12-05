"""Unit tests for Week 1 data loading and profiling modules."""

import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.data_loader import (
    compare_severity_distribution,
    generate_sample_indices,
    load_sample_by_indices,
)
from src.profiling import (
    build_leakage_risk_table,
    build_missing_table,
    count_duplicates,
    summarize_structure,
)


class TestWeek1Modules(unittest.TestCase):
    """Verify sampling reproducibility and profiling outputs."""

    def test_generate_sample_indices_reproducible(self) -> None:
        idx1 = generate_sample_indices(100, n_rows=10, random_state=42)
        idx2 = generate_sample_indices(100, n_rows=10, random_state=42)
        self.assertEqual(len(idx1), 10)
        self.assertTrue((idx1 == idx2).all())
        self.assertTrue((idx1[:-1] < idx1[1:]).all())

    def test_load_sample_by_indices_chunked(self) -> None:
        df = pd.DataFrame({"ID": [f"A-{i}" for i in range(25)], "Severity": [2] * 25})
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "test.csv"
            df.to_csv(csv_path, index=False)
            indices = generate_sample_indices(25, n_rows=5, random_state=42)
            sampled = load_sample_by_indices(csv_path, indices, chunk_size=7)
            self.assertEqual(len(sampled), 5)
            self.assertEqual(sampled["ID"].tolist(), df.iloc[indices]["ID"].tolist())

    def test_compare_severity_distribution(self) -> None:
        full_counts = pd.Series({1: 10, 2: 80, 3: 10})
        sample_df = pd.DataFrame({"Severity": [1, 2, 2, 2, 2, 2, 2, 2, 2, 3]})
        comp = compare_severity_distribution(full_counts, sample_df)
        self.assertEqual(comp.loc[2, "diff_pct_points"], 0.0)

    def test_profiling_functions(self) -> None:
        df = pd.DataFrame(
            {
                "ID": ["A-1", "A-1", "A-2"],
                "Severity": [2, 2, 3],
                "End_Time": ["2020-01-01", None, "2020-01-02"],
                "State": ["CA", "CA", "TX"],
            }
        )
        struct = summarize_structure(df)
        self.assertEqual(struct["n_rows"], 3)
        self.assertEqual(struct["n_cols"], 4)

        dups = count_duplicates(df)
        self.assertEqual(dups["exact_duplicate_rows"], 0)
        self.assertEqual(dups["duplicate_ids"], 1)

        missing = build_missing_table(df)
        end_time_row = missing[missing["column"] == "End_Time"].iloc[0]
        self.assertEqual(end_time_row["missing_count"], 1)

        risk = build_leakage_risk_table(df)
        risk_map = dict(zip(risk["column"], risk["risk_category"]))
        self.assertEqual(risk_map["Severity"], "Target")
        self.assertEqual(risk_map["End_Time"], "Leakage / Post-Event")
        self.assertEqual(risk_map["ID"], "Non-Informative / Bias")
        self.assertEqual(risk_map["State"], "Candidate Feature")


if __name__ == "__main__":
    unittest.main()
