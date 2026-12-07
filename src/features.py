"""Leakage-free feature engineering and scikit-learn preprocessing pipeline."""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

from config import EVENING_RUSH_HOURS, MORNING_RUSH_HOURS, RANDOM_STATE, TARGET_COL

WEATHER_KEYWORDS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("Storm_Thunder", ("thunder", "t-storm", "storm", "tornado", "squall", "funnel")),
    ("Snow_Ice", ("snow", "sleet", "ice", "freezing", "hail", "blizzard", "wintry")),
    ("Rain", ("rain", "drizzle", "shower", "precipitation")),
    ("Fog_Haze", ("fog", "mist", "haze", "smoke", "ash")),
    ("Wind_Dust", ("wind", "dust", "sand", "blowing")),
    ("Cloudy", ("cloud", "overcast")),
    ("Clear", ("fair", "clear")),
)


def _map_weather_label(value: object) -> str:
    """Map raw Weather_Condition string to a simplified weather category."""
    if pd.isna(value):
        return "Unknown"
    text = str(value).strip().lower()
    for category, keywords in WEATHER_KEYWORDS:
        if any(kw in text for kw in keywords):
            return category
    return "Other"


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """Derive leakage-free calendar and rush-hour features from Start_Time."""
    out = df.copy()
    start_dt = pd.to_datetime(out["Start_Time"], format="mixed")
    out["hour"] = start_dt.dt.hour
    out["day_of_week"] = start_dt.dt.dayofweek
    out["month"] = start_dt.dt.month
    out["year"] = start_dt.dt.year
    out["is_weekend"] = out["day_of_week"] >= 5
    rush_hours = MORNING_RUSH_HOURS + EVENING_RUSH_HOURS
    out["is_rush_hour"] = out["hour"].isin(rush_hours) & (~out["is_weekend"])
    return out


def add_weather_category(df: pd.DataFrame) -> pd.DataFrame:
    """Create simplified weather_category column from Weather_Condition."""
    out = df.copy()
    mapping = {val: _map_weather_label(val) for val in out["Weather_Condition"].unique()}
    out["weather_category"] = out["Weather_Condition"].map(mapping).fillna("Unknown")
    return out


def build_safe_features(df: pd.DataFrame) -> pd.DataFrame:
    """Apply all leakage-free feature engineering steps and return new DataFrame."""
    out = add_time_features(df)
    out = add_weather_category(out)
    return out


def _bool_to_int(frame: pd.DataFrame) -> pd.DataFrame:
    """Cast boolean columns to int8 so SimpleImputer accepts them."""
    return frame.astype("int8")


def build_preprocessing_pipeline(
    numeric_cols: list[str],
    categorical_cols: list[str],
    bool_cols: list[str],
    sparse_output: bool = True,
) -> ColumnTransformer:
    """Build a ColumnTransformer that fits imputation/encoding/scaling on train only."""
    numeric_pipe = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median", add_indicator=True)),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_pipe = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="constant", fill_value="Unknown")),
            ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=sparse_output)),
        ]
    )
    bool_pipe = Pipeline(
        steps=[
            ("to_int", FunctionTransformer(_bool_to_int, validate=False)),
            ("imputer", SimpleImputer(strategy="most_frequent")),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipe, numeric_cols),
            ("cat", categorical_pipe, categorical_cols),
            ("bool", bool_pipe, bool_cols),
        ],
        remainder="drop",
    )


def split_features_target(
    df: pd.DataFrame,
    feature_cols: list[str],
    target_col: str = TARGET_COL,
    test_size: float = 0.2,
    random_state: int = RANDOM_STATE,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Stratified train/test split performed before any preprocessing fit."""
    X = df[feature_cols].copy()
    y = df[target_col].copy()
    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
