"""Multi-metric evaluation and confusion-matrix plotting for imbalanced Severity."""

from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    roc_auc_score,
)
from sklearn.pipeline import Pipeline

from config import FIGURE_DPI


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
