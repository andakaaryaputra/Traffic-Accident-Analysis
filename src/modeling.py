"""Model definitions, cross-validation, lightweight tuning, and leakage audit."""

import logging
from typing import Any

import pandas as pd
from sklearn.base import BaseEstimator
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline

from config import (
    CV_FOLDS,
    LEAKAGE_COLUMNS,
    MODEL_BOOL_COLS,
    MODEL_CATEGORICAL_COLS,
    MODEL_NUMERIC_COLS,
    NON_INFORMATIVE_OR_BIAS_COLUMNS,
    RANDOM_STATE,
    TEMPORAL_SPLIT_YEAR,
)
from src.features import build_preprocessing_pipeline

logger = logging.getLogger(__name__)


def get_model_feature_lists() -> tuple[list[str], list[str], list[str]]:
    """Return (numeric_cols, categorical_cols, bool_cols) for modeling."""
    return (
        list(MODEL_NUMERIC_COLS),
        list(MODEL_CATEGORICAL_COLS),
        list(MODEL_BOOL_COLS),
    )


def audit_feature_list_for_leakage(feature_cols: list[str]) -> list[str]:
    """Return any forbidden leakage or bias columns found in feature_cols."""
    forbidden = set(LEAKAGE_COLUMNS) | set(NON_INFORMATIVE_OR_BIAS_COLUMNS) | {"Severity", "year"}
    return [col for col in feature_cols if col in forbidden]


def temporal_train_test_split(
    df: pd.DataFrame,
    feature_cols: list[str],
    target_col: str = "Severity",
    split_year: int = TEMPORAL_SPLIT_YEAR,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Split data chronologically: year < split_year for train, >= split_year for test."""
    train_mask = df["year"] < split_year
    test_mask = df["year"] >= split_year
    return (
        df.loc[train_mask, feature_cols].copy(),
        df.loc[test_mask, feature_cols].copy(),
        df.loc[train_mask, target_col].copy(),
        df.loc[test_mask, target_col].copy(),
    )


def build_candidate_pipelines(
    numeric_cols: list[str],
    categorical_cols: list[str],
    bool_cols: list[str],
) -> dict[str, Pipeline]:
    """Construct baseline and tree/boosting sklearn Pipelines."""
    sparse_prep = build_preprocessing_pipeline(numeric_cols, categorical_cols, bool_cols, sparse_output=True)
    dense_prep = build_preprocessing_pipeline(numeric_cols, categorical_cols, bool_cols, sparse_output=False)

    models: dict[str, tuple[Any, BaseEstimator]] = {
        "dummy_most_frequent": (
            sparse_prep,
            DummyClassifier(strategy="most_frequent"),
        ),
        "logistic_regression": (
            sparse_prep,
            LogisticRegression(solver="saga", max_iter=40, tol=1e-2, class_weight="balanced", random_state=RANDOM_STATE),
        ),
        "random_forest": (
            sparse_prep,
            RandomForestClassifier(
                n_estimators=50,
                max_depth=14,
                min_samples_leaf=25,
                class_weight="balanced_subsample",
                n_jobs=-1,
                random_state=RANDOM_STATE,
            ),
        ),
        "hist_gradient_boosting": (
            dense_prep,
            HistGradientBoostingClassifier(
                max_iter=120,
                max_depth=8,
                learning_rate=0.1,
                class_weight="balanced",
                random_state=RANDOM_STATE,
            ),
        ),
    }

    return {
        name: Pipeline(steps=[("preprocessor", prep), ("classifier", clf)])
        for name, (prep, clf) in models.items()
    }


def run_cross_validation(
    pipelines: dict[str, Pipeline],
    X_train: pd.DataFrame,
    y_train: pd.Series,
    cv_folds: int = CV_FOLDS,
) -> pd.DataFrame:
    """Evaluate candidate pipelines using StratifiedKFold CV on train data only."""
    cv = StratifiedKFold(n_splits=cv_folds, shuffle=True, random_state=RANDOM_STATE)
    rows: list[dict[str, float | str]] = []

    for name, pipe in pipelines.items():
        logger.info("Running %d-fold CV for %s...", cv_folds, name)
        scores = cross_validate(
            pipe,
            X_train,
            y_train,
            cv=cv,
            scoring=["f1_macro", "f1_weighted", "accuracy"],
            n_jobs=1,
        )
        rows.append(
            {
                "model": name,
                "cv_f1_macro_mean": round(float(scores["test_f1_macro"].mean()), 4),
                "cv_f1_macro_std": round(float(scores["test_f1_macro"].std()), 4),
                "cv_f1_weighted_mean": round(float(scores["test_f1_weighted"].mean()), 4),
                "cv_accuracy_mean": round(float(scores["test_accuracy"].mean()), 4),
            }
        )

    return pd.DataFrame(rows).sort_values("cv_f1_macro_mean", ascending=False).reset_index(drop=True)
