"""Project configuration constants and file paths."""

from pathlib import Path

# Base paths
PROJECT_ROOT: Path = Path(__file__).resolve().parent
RAW_DATA_PATH: Path = PROJECT_ROOT / "US_Accidents_March23.csv"
DATA_DIR: Path = PROJECT_ROOT / "data"
SAMPLE_DATA_PATH: Path = DATA_DIR / "us_accidents_sample_500k.csv"
REPORTS_DIR: Path = PROJECT_ROOT / "reports"
DOCS_DIR: Path = PROJECT_ROOT / "docs"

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
