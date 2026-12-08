"""Unit tests for modeling, leakage audit, and multi-metric evaluation."""

import tempfile
import unittest
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

matplotlib.use("Agg")

from src.evaluation import (
    compute_permutation_importance,
    evaluate_classifier,
    plot_normalized_confusion_matrix,
    plot_permutation_importance,
)
from src.features import split_features_target
from src.modeling import (
    audit_feature_list_for_leakage,
    build_candidate_pipelines,
    get_model_feature_lists,
    run_cross_validation,
    temporal_train_test_split,
)


class TestWeek5Modeling(unittest.TestCase):
    """Verify leak-free pipelines, CV, temporal split, and evaluation outputs."""

    def _synthetic_df(self) -> pd.DataFrame:
        n = 40
        return pd.DataFrame(
            {
                "Severity": [1, 2, 2, 3, 4, 2, 2, 3] * 5,
                "year": [2020, 2020, 2021, 2021, 2022, 2022, 2023, 2023] * 5,
                "Start_Lat": [34.0 + i * 0.01 for i in range(n)],
                "Start_Lng": [-118.0 - i * 0.01 for i in range(n)],
                "Temperature(F)": [60.0 + (i % 15) for i in range(n)],
                "Wind_Chill(F)": [58.0 + (i % 15) for i in range(n)],
                "Humidity(%)": [50.0 + (i % 30) for i in range(n)],
                "Pressure(in)": [29.8 + (i % 5) * 0.1 for i in range(n)],
                "Visibility(mi)": [10.0 - (i % 4) for i in range(n)],
                "Wind_Speed(mph)": [5.0 + (i % 10) for i in range(n)],
                "Precipitation(in)": [0.0 if i % 2 == 0 else 0.1 for i in range(n)],
                "hour": [i % 24 for i in range(n)],
                "day_of_week": [i % 7 for i in range(n)],
                "month": [(i % 12) + 1 for i in range(n)],
                "weather_category": ["Clear", "Cloudy", "Rain", "Fog_Haze"] * 10,
                "Wind_Direction": ["Calm", "N", "S", "W"] * 10,
                "Sunrise_Sunset": ["Day", "Night"] * 20,
                "Timezone": ["US/Pacific", "US/Eastern"] * 20,
                "State": ["CA", "FL", "TX", "NY"] * 10,
                "is_weekend": [i % 7 >= 5 for i in range(n)],
                "is_rush_hour": [i % 3 == 0 for i in range(n)],
                "Traffic_Signal": [i % 2 == 0 for i in range(n)],
                "Crossing": [i % 4 == 0 for i in range(n)],
                "Junction": [i % 5 == 0 for i in range(n)],
                "Stop": [False] * n,
                "Station": [False] * n,
                "Amenity": [False] * n,
                "Railway": [False] * n,
                "Give_Way": [False] * n,
                "No_Exit": [False] * n,
                "Traffic_Calming": [False] * n,
            }
        )

    def test_leakage_audit(self) -> None:
        num_cols, cat_cols, bool_cols = get_model_feature_lists()
        self.assertEqual(audit_feature_list_for_leakage(num_cols + cat_cols + bool_cols), [])
        hits = audit_feature_list_for_leakage(num_cols + ["Distance(mi)", "End_Time", "Source"])
        self.assertEqual(set(hits), {"Distance(mi)", "End_Time", "Source"})

    def test_cv_evaluation_and_temporal_split(self) -> None:
        df = self._synthetic_df()
        num_cols, cat_cols, bool_cols = get_model_feature_lists()
        features = num_cols + cat_cols + bool_cols

        X_tr, X_te, y_tr, y_te = split_features_target(df, features, test_size=0.25)
        pipes = build_candidate_pipelines(num_cols, cat_cols, bool_cols)
        cv_df = run_cross_validation(pipes, X_tr, y_tr, cv_folds=2)
        self.assertEqual(len(cv_df), 4)

        pipes["logistic_regression"].fit(X_tr, y_tr)
        summary, rep_df, cm = evaluate_classifier("logistic_regression", pipes["logistic_regression"], X_te, y_te)
        self.assertIn("f1_macro", summary)
        self.assertIn("roc_auc_ovr_macro", summary)
        self.assertFalse(rep_df.empty)

        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir) / "cm.png"
            plot_normalized_confusion_matrix(cm, sorted(y_te.unique()), "logistic_regression", out)
            imp_df = compute_permutation_importance(pipes["logistic_regression"], X_te, y_te, n_repeats=2)
            self.assertEqual(len(imp_df), len(features))
            imp_png = Path(tmpdir) / "imp.png"
            plot_permutation_importance(imp_df, top_n=5, output_path=imp_png)
            plt.close("all")
            self.assertTrue(out.exists())
            self.assertTrue(imp_png.exists())

        X_tr_t, X_te_t, _, _ = temporal_train_test_split(df, features, split_year=2022)
        self.assertEqual(len(X_tr_t), 20)
        self.assertEqual(len(X_te_t), 20)


if __name__ == "__main__":
    unittest.main()
