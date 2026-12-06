"""Unit tests for Week 3 EDA aggregations and visualization functions."""

import tempfile
import unittest
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

matplotlib.use("Agg")

from src.eda import (
    aggregate_by_time_unit,
    compute_numeric_correlation,
    count_by_year_and_source,
    severity_proportion_by_group,
)
from src.visualization import (
    plot_correlation_heatmap,
    plot_hourly_and_weekday_trends,
    plot_monthly_and_yearly_trends,
    plot_numeric_distributions,
    plot_severity_by_hour_and_daylight,
    plot_severity_distribution,
)


class TestWeek3EDA(unittest.TestCase):
    """Verify EDA summaries and figure generation."""

    def _sample_df(self) -> pd.DataFrame:
        return pd.DataFrame(
            {
                "Severity": [1, 2, 2, 3, 4, 2],
                "Temperature(F)": [60.0, 65.0, 70.0, 55.0, 40.0, 75.0],
                "Humidity(%)": [50.0, 60.0, 70.0, 80.0, 90.0, 55.0],
                "Pressure(in)": [29.9, 30.0, 30.1, 29.8, 29.7, 30.0],
                "Visibility(mi)": [10.0, 10.0, 8.0, 5.0, 2.0, 10.0],
                "Wind_Speed(mph)": [5.0, 7.0, 10.0, 12.0, 15.0, 6.0],
                "Precipitation(in)": [0.0, 0.0, 0.01, 0.1, 0.2, 0.0],
                "hour": [8, 8, 17, 18, 2, 12],
                "day_of_week": [0, 1, 2, 3, 5, 6],
                "month": [1, 2, 6, 11, 12, 7],
                "year": [2020, 2020, 2021, 2021, 2022, 2022],
                "Source": ["Source1", "Source2", "Source1", "Source1", "Source2", "Source3"],
                "Sunrise_Sunset": ["Day", "Day", "Day", "Night", "Night", "Day"],
            }
        )

    def test_eda_aggregations(self) -> None:
        df = self._sample_df()
        corr = compute_numeric_correlation(df)
        self.assertEqual(corr.loc["Severity", "Severity"], 1.0)

        hourly = aggregate_by_time_unit(df, "hour")
        self.assertEqual(hourly["count"].sum(), 6)

        sev_day = severity_proportion_by_group(df, "Sunrise_Sunset")
        self.assertAlmostEqual(float(sev_day.loc["Day"].sum()), 100.0, places=1)

        ys = count_by_year_and_source(df)
        self.assertEqual(int(ys.values.sum()), 6)

    def test_visualizations_save_png(self) -> None:
        df = self._sample_df()
        corr = compute_numeric_correlation(df)
        ys = count_by_year_and_source(df)
        sev_h = severity_proportion_by_group(df, "hour")
        sev_d = severity_proportion_by_group(df, "Sunrise_Sunset")

        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir)
            plot_severity_distribution(df, out / "01.png")
            plot_numeric_distributions(df, out / "02.png")
            plot_correlation_heatmap(corr, out / "03.png")
            plot_hourly_and_weekday_trends(df, out / "04.png")
            plot_monthly_and_yearly_trends(df, ys, out / "05.png")
            plot_severity_by_hour_and_daylight(sev_h, sev_d, out / "06.png")
            plt.close("all")
            for i in range(1, 7):
                self.assertTrue((out / f"0{i}.png").exists())


if __name__ == "__main__":
    unittest.main()
