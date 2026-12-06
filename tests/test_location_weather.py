"""Unit tests for Week 4 geographic, weather, and road-condition analysis."""

import tempfile
import unittest
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

matplotlib.use("Agg")

from src.eda import severity_proportion_by_group
from src.location_weather import (
    chi_square_test,
    kruskal_weather_by_severity,
    sample_geo_points,
    summarize_road_features,
    top_locations,
)
from src.visualization import (
    plot_road_features_high_severity,
    plot_top_states_and_cities,
    plot_us_accident_map,
    plot_weather_severity_proportions,
)


class TestWeek4LocationWeather(unittest.TestCase):
    """Verify statistical tests, aggregations, and Week 4 plots."""

    def _sample_df(self) -> pd.DataFrame:
        return pd.DataFrame(
            {
                "Severity": [1, 2, 2, 3, 4, 2, 3, 4],
                "State": ["CA", "CA", "FL", "TX", "CA", "FL", "TX", "NY"],
                "City": ["LA", "LA", "Miami", "Houston", "LA", "Miami", "Dallas", "NYC"],
                "Start_Lat": [34.0, 34.1, 25.7, 29.7, 34.2, 25.8, 32.7, 40.7],
                "Start_Lng": [-118.2, -118.3, -80.2, -95.3, -118.1, -80.3, -96.8, -74.0],
                "weather_category": ["Clear", "Clear", "Rain", "Cloudy", "Snow_Ice", "Rain", "Fog_Haze", "Clear"],
                "Temperature(F)": [72.0, 75.0, 80.0, 65.0, 30.0, 78.0, 55.0, 68.0],
                "Visibility(mi)": [10.0, 10.0, 4.0, 8.0, 1.0, 5.0, 2.0, 10.0],
                "Humidity(%)": [45.0, 50.0, 85.0, 70.0, 90.0, 80.0, 88.0, 60.0],
                "Wind_Speed(mph)": [5.0, 6.0, 12.0, 8.0, 18.0, 10.0, 4.0, 7.0],
                "Precipitation(in)": [0.0, 0.0, 0.2, 0.0, 0.3, 0.1, 0.0, 0.0],
                "Junction": [False, False, True, True, True, False, True, False],
                "Traffic_Signal": [True, True, False, False, False, True, False, True],
            }
        )

    def test_location_and_stat_tests(self) -> None:
        df = self._sample_df()
        top_st = top_locations(df, "State", 2)
        self.assertEqual(top_st.iloc[0]["State"], "CA")
        self.assertEqual(top_st.iloc[0]["count"], 3)

        geo = sample_geo_points(df, n_points=5)
        self.assertEqual(len(geo), 5)

        chi_res = chi_square_test(df, "weather_category")
        self.assertIn("cramers_v", chi_res)

        kw = kruskal_weather_by_severity(df, numeric_cols=("Temperature(F)", "Visibility(mi)"))
        self.assertEqual(len(kw), 2)

        road = summarize_road_features(df, road_cols=("Junction", "Traffic_Signal"))
        self.assertEqual(len(road), 2)

    def test_week4_plots(self) -> None:
        df = self._sample_df()
        top_st = top_locations(df, "State", 3)
        top_ct = top_locations(df, "City", 3)
        geo = sample_geo_points(df, n_points=5)
        sev_w = severity_proportion_by_group(df, "weather_category")
        road = summarize_road_features(df, road_cols=("Junction", "Traffic_Signal"))

        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir)
            plot_top_states_and_cities(top_st, top_ct, out / "07.png")
            plot_us_accident_map(geo, out / "08.png")
            plot_weather_severity_proportions(sev_w, out / "09.png")
            plot_road_features_high_severity(road, out / "10.png")
            plt.close("all")
            for i in range(7, 11):
                self.assertTrue((out / f"{i:02d}.png").exists())


if __name__ == "__main__":
    unittest.main()
