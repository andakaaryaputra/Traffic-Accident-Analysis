"""Unit tests for Week 2 cleaning and leakage-free feature engineering."""

import unittest

import numpy as np
import pandas as pd

from src.cleaning import run_cleaning_pipeline
from src.features import (
    build_preprocessing_pipeline,
    build_safe_features,
    split_features_target,
)


class TestWeek2Modules(unittest.TestCase):
    """Verify cleaning transformations, logging, and train-only preprocessing."""

    def _sample_df(self) -> pd.DataFrame:
        return pd.DataFrame(
            {
                "ID": ["A-1", "A-2", "A-2", "A-3", "A-4", "A-5"],
                "Severity": [2, 3, 3, 2, 2, 3],
                "Start_Time": [
                    "2021-01-04 08:15:00",
                    "2021-01-09 17:30:00.123456",
                    "2021-01-09 17:30:00.123456",
                    "2021-02-10 12:00:00",
                    "2021-03-15 18:00:00",
                    "2021-04-20 07:30:00",
                ],
                "End_Time": [
                    "2021-01-04 09:00:00",
                    "2021-01-09 17:00:00",  # earlier than Start_Time
                    "2021-01-09 17:00:00",
                    "2021-02-10 13:00:00",
                    "2021-03-15 19:00:00",
                    "2021-04-20 08:00:00",
                ],
                "Temperature(F)": [70.0, 207.0, 207.0, 50.0, np.nan, 65.0],
                "Pressure(in)": [29.9, 0.0, 0.0, 30.1, 29.8, 30.0],
                "Wind_Direction": ["CALM", "North", "North", "VAR", None, "W"],
                "Weather_Condition": ["Fair", "Light Rain", "Light Rain", "Thunderstorm", None, "Fog"],
                "Junction": [False, True, True, False, False, True],
            }
        )

    def test_cleaning_pipeline(self) -> None:
        df = self._sample_df()
        clean_df, log_df = run_cleaning_pipeline(df)
        self.assertEqual(len(clean_df), 5)  # 1 duplicate ID removed
        self.assertTrue(pd.isna(clean_df.loc[1, "End_Time"]))  # End < Start -> NaT
        self.assertTrue(pd.isna(clean_df.loc[1, "Temperature(F)"]))  # 207 -> NaN
        self.assertTrue(pd.isna(clean_df.loc[1, "Pressure(in)"]))  # 0.0 -> NaN
        self.assertEqual(clean_df.loc[0, "Wind_Direction"], "Calm")
        self.assertEqual(clean_df.loc[1, "Wind_Direction"], "N")
        self.assertEqual(clean_df.loc[2, "Wind_Direction"], "Variable")
        self.assertEqual(len(log_df), 4)

    def test_safe_features_and_pipeline(self) -> None:
        df = self._sample_df()
        clean_df, _ = run_cleaning_pipeline(df)
        feat_df = build_safe_features(clean_df)

        # 2021-01-04 is Monday 08:15 -> weekday & rush hour
        self.assertEqual(feat_df.loc[0, "hour"], 8)
        self.assertFalse(bool(feat_df.loc[0, "is_weekend"]))
        self.assertTrue(bool(feat_df.loc[0, "is_rush_hour"]))
        # 2021-01-09 is Saturday 17:30 -> weekend & not rush hour
        self.assertTrue(bool(feat_df.loc[1, "is_weekend"]))
        self.assertFalse(bool(feat_df.loc[1, "is_rush_hour"]))
        self.assertEqual(feat_df.loc[0, "weather_category"], "Clear")
        self.assertEqual(feat_df.loc[1, "weather_category"], "Rain")
        self.assertEqual(feat_df.loc[2, "weather_category"], "Storm_Thunder")
        self.assertEqual(feat_df.loc[3, "weather_category"], "Unknown")

        X_train, X_test, _, _ = split_features_target(
            feat_df,
            feature_cols=["Temperature(F)", "weather_category", "is_weekend"],
            test_size=0.4,
        )
        pipe = build_preprocessing_pipeline(
            numeric_cols=["Temperature(F)"],
            categorical_cols=["weather_category"],
            bool_cols=["is_weekend"],
        )
        X_tr = pipe.fit_transform(X_train)
        X_te = pipe.transform(X_test)
        self.assertEqual(X_tr.shape[0], len(X_train))
        self.assertEqual(X_te.shape[0], len(X_test))


if __name__ == "__main__":
    unittest.main()
