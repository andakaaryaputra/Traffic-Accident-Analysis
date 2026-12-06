"""Project configuration constants and file paths."""

from pathlib import Path

# Base paths
PROJECT_ROOT: Path = Path(__file__).resolve().parent
RAW_DATA_PATH: Path = PROJECT_ROOT / "US_Accidents_March23.csv"
DATA_DIR: Path = PROJECT_ROOT / "data"
SAMPLE_DATA_PATH: Path = DATA_DIR / "us_accidents_sample_500k.csv"
CLEAN_DATA_PATH: Path = DATA_DIR / "us_accidents_clean.csv"
REPORTS_DIR: Path = PROJECT_ROOT / "reports"
FIGURES_DIR: Path = REPORTS_DIR / "figures"
DOCS_DIR: Path = PROJECT_ROOT / "docs"
FIGURE_DPI: int = 150

# Physical validity bounds for sensor/weather columns (outside -> NaN)
NUMERIC_VALID_BOUNDS: dict[str, tuple[float, float]] = {
    "Temperature(F)": (-60.0, 135.0),
    "Wind_Chill(F)": (-80.0, 135.0),
    "Humidity(%)": (0.0, 100.0),
    "Pressure(in)": (20.0, 33.0),
    "Visibility(mi)": (0.0, 50.0),
    "Wind_Speed(mph)": (0.0, 150.0),
    "Precipitation(in)": (0.0, 50.0),
}

# Rush hour definitions (24-hour local time)
MORNING_RUSH_HOURS: tuple[int, ...] = (7, 8, 9)
EVENING_RUSH_HOURS: tuple[int, ...] = (16, 17, 18, 19)

# Sampling & reproducibility
SAMPLE_SIZE: int = 500_000
RANDOM_STATE: int = 42
CHUNK_SIZE: int = 250_000
TARGET_COL: str = "Severity"

# Leakage & risk audit configuration
LEAKAGE_COLUMNS: tuple[str, ...] = (
    "End_Time",
    "End_Lat",
    "End_Lng",
    "Distance(mi)",
    "Description",
)
NON_INFORMATIVE_OR_BIAS_COLUMNS: tuple[str, ...] = (
    "ID",
    "Source",
    "Country",
    "Turning_Loop",
)
