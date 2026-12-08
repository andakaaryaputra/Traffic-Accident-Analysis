"""Multi-metric evaluation and confusion-matrix plotting for imbalanced Severity."""

from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.inspection import permutation_importance
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    roc_auc_score,
)
from sklearn.pipeline import Pipeline

from config import FIGURE_DPI, RANDOM_STATE


def evaluate_classifier(
    model_name: str,
    pipeline: Pipeline,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> tuple[dict[str, Any], pd.DataFrame, np.ndarray]:
    """Compute F1-macro, F1-weighted, ROC-AUC (OvR), per-class report, and normalized CM."""
    y_pred = pipeline.predict(X_test)
    labels = sorted(y_test.unique())

    roc_auc = float("nan")
    if hasattr(pipeline, "predict_proba"):
        y_proba = pipeline.predict_proba(X_test)
        if y_proba.shape[1] == len(labels):
            roc_auc = round(
                float(roc_auc_score(y_test, y_proba, multi_class="ovr", average="macro")),
                4,
            )

    summary = {
        "model": model_name,
        "f1_macro": round(float(f1_score(y_test, y_pred, average="macro")), 4),
        "f1_weighted": round(float(f1_score(y_test, y_pred, average="weighted")), 4),
        "accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
        "roc_auc_ovr_macro": roc_auc,
    }

    report_dict = classification_report(y_test, y_pred, labels=labels, output_dict=True, zero_division=0)
    report_df = pd.DataFrame(report_dict).T.round(4)
    cm_norm = confusion_matrix(y_test, y_pred, labels=labels, normalize="true")
    return summary, report_df, cm_norm


def plot_normalized_confusion_matrix(
    cm_norm: np.ndarray,
    labels: list[int],
    model_name: str,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot row-normalized confusion matrix heatmap."""
    fig, ax = plt.subplots(figsize=(6.5, 5.2))
    sns.heatmap(
        cm_norm,
        annot=True,
        fmt=".2%",
        cmap="Blues",
        xticklabels=[f"Pred {l}" for l in labels],
        yticklabels=[f"True {l}" for l in labels],
        vmin=0.0,
        vmax=1.0,
        ax=ax,
    )
    ax.set_title(f"Normalized Confusion Matrix — {model_name}", fontsize=11, fontweight="bold")
    ax.set_xlabel("Prediksi Severity")
    ax.set_ylabel("Aktual Severity")
    fig.tight_layout()
    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=FIGURE_DPI, bbox_inches="tight")
    return fig


def compute_permutation_importance(
    pipeline: Pipeline,
    X_test: pd.DataFrame,
    y_test: pd.Series,
    n_repeats: int = 5,
    max_samples: int = 20_000,
) -> pd.DataFrame:
    """Compute F1-macro permutation importance on a stratified test subsample."""
    if len(X_test) > max_samples:
        X_sub = X_test.sample(n=max_samples, random_state=RANDOM_STATE)
        y_sub = y_test.loc[X_sub.index]
    else:
        X_sub, y_sub = X_test, y_test

    result = permutation_importance(
        pipeline,
        X_sub,
        y_sub,
        scoring="f1_macro",
        n_repeats=n_repeats,
        random_state=RANDOM_STATE,
        n_jobs=1,
    )
    importance_df = pd.DataFrame(
        {
            "feature": X_sub.columns,
            "importance_mean": result.importances_mean.round(4),
            "importance_std": result.importances_std.round(4),
        }
    )
    return importance_df.sort_values("importance_mean", ascending=False).reset_index(drop=True)


def plot_permutation_importance(
    importance_df: pd.DataFrame,
    top_n: int = 15,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot horizontal bar chart of top permutation importances."""
    top_df = importance_df.head(top_n).sort_values("importance_mean", ascending=True)
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.barh(
        top_df["feature"],
        top_df["importance_mean"],
        xerr=top_df["importance_std"],
        color="#0072B2",
        alpha=0.9,
    )
    ax.set_title(f"Top {top_n} Permutation Importance (Metrik: F1-Macro)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Penurunan F1-Macro Rata-rata Saat Fitur Diacak")
    ax.set_ylabel("Fitur")
    fig.tight_layout()
    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=FIGURE_DPI, bbox_inches="tight")
    return fig
