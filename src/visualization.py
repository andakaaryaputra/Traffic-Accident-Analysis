"""Reusable, publication-quality visualization functions for US Accidents."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from config import FIGURE_DPI

sns.set_theme(style="whitegrid", palette="colorblind")

DAY_LABELS: list[str] = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
MONTH_LABELS: list[str] = [
    "Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
    "Jul", "Agu", "Sep", "Okt", "Nov", "Des",
]


def _save_figure(fig: plt.Figure, output_path: Path | None) -> plt.Figure:
    """Save figure to disk if output_path is provided."""
    fig.tight_layout()
    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=FIGURE_DPI, bbox_inches="tight")
    return fig


def plot_severity_distribution(
    df: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot Severity count and percentage distribution."""
    counts = df["Severity"].value_counts().sort_index()
    pcts = counts / len(df) * 100
    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(counts.index.astype(str), counts.values, color=sns.color_palette("colorblind", 4))
    for bar, pct in zip(bars, pcts):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{int(bar.get_height()):,}\n({pct:.2f}%)",
            ha="center",
            va="bottom",
            fontsize=9,
        )
    ax.set_title("Distribusi Tingkat Keparahan Kecelakaan (Severity)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Tingkat Severity (1 = Teringan, 4 = Terberat)")
    ax.set_ylabel("Jumlah Kejadian (baris)")
    ax.set_ylim(0, counts.max() * 1.15)
    return _save_figure(fig, output_path)


def plot_numeric_distributions(
    df: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot histograms with median lines for key weather numeric features."""
    cols = [
        ("Temperature(F)", "Suhu Udara (°F)"),
        ("Humidity(%)", "Kelembapan Relatif (%)"),
        ("Visibility(mi)", "Jarak Pandang (mil)"),
        ("Wind_Speed(mph)", "Kecepatan Angin (mph)"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(11, 7))
    for ax, (col, label) in zip(axes.flat, cols):
        series = df[col].dropna()
        ax.hist(series, bins=40, color="#0072B2", alpha=0.85, edgecolor="white")
        med = series.median()
        ax.axvline(med, color="#D55E00", linestyle="--", linewidth=1.5, label=f"Median: {med:.1f}")
        ax.set_title(f"Distribusi {label}", fontsize=10, fontweight="bold")
        ax.set_xlabel(label)
        ax.set_ylabel("Frekuensi (baris)")
        ax.legend(fontsize=8)
    fig.suptitle("Distribusi Fitur Numerik Cuaca (Sampel 500.000 Baris)", fontsize=13, fontweight="bold")
    return _save_figure(fig, output_path)


def plot_correlation_heatmap(
    corr_matrix: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot Spearman correlation heatmap for numeric features."""
    fig, ax = plt.subplots(figsize=(8.5, 6.5))
    sns.heatmap(
        corr_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        square=True,
        ax=ax,
    )
    ax.set_title("Matriks Korelasi Spearman Antar Fitur Numerik", fontsize=12, fontweight="bold")
    return _save_figure(fig, output_path)


def plot_hourly_and_weekday_trends(
    df: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot accident counts by hour of day and day of week side by side."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    hourly = df["hour"].value_counts().sort_index()
    axes[0].plot(hourly.index, hourly.values, marker="o", color="#0072B2", linewidth=2)
    axes[0].set_title("Tren Kejadian per Jam (Waktu Lokal)", fontsize=11, fontweight="bold")
    axes[0].set_xlabel("Jam (0–23)")
    axes[0].set_ylabel("Jumlah Kejadian (baris)")
    axes[0].set_xticks(range(0, 24, 2))
    axes[0].set_ylim(0, hourly.max() * 1.1)

    daily = df["day_of_week"].value_counts().reindex(range(7), fill_value=0)
    axes[1].bar(DAY_LABELS, daily.values, color="#009E73")
    axes[1].set_title("Tren Kejadian per Hari dalam Seminggu", fontsize=11, fontweight="bold")
    axes[1].set_xlabel("Hari")
    axes[1].set_ylabel("Jumlah Kejadian (baris)")
    axes[1].set_ylim(0, daily.max() * 1.1)

    return _save_figure(fig, output_path)


def plot_monthly_and_yearly_trends(
    df: pd.DataFrame,
    year_source_ct: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot monthly trend and yearly trend stacked by Source (artifact check)."""
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.5))

    monthly = df["month"].value_counts().reindex(range(1, 13), fill_value=0)
    axes[0].bar(MONTH_LABELS, monthly.values, color="#56B4E9")
    axes[0].set_title("Tren Kejadian per Bulan", fontsize=11, fontweight="bold")
    axes[0].set_xlabel("Bulan")
    axes[0].set_ylabel("Jumlah Kejadian (baris)")
    axes[0].set_ylim(0, monthly.max() * 1.1)

    year_source_ct.plot(kind="bar", stacked=True, ax=axes[1], colormap="viridis")
    axes[1].set_title("Tren Tahunan Menurut Sumber Data (Cek Artefak)", fontsize=11, fontweight="bold")
    axes[1].set_xlabel("Tahun")
    axes[1].set_ylabel("Jumlah Kejadian (baris)")
    axes[1].tick_params(axis="x", rotation=0)
    axes[1].legend(title="Source")

    return _save_figure(fig, output_path)


def plot_severity_by_hour_and_daylight(
    sev_hour_pct: pd.DataFrame,
    sev_daylight_pct: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot Severity proportion (%) by hour and by Sunrise_Sunset (Day vs Night)."""
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8))

    sev_hour_pct.plot(kind="bar", stacked=True, ax=axes[0], colormap="cividis", width=0.85)
    axes[0].set_title("Proporsi Severity (%) per Jam", fontsize=11, fontweight="bold")
    axes[0].set_xlabel("Jam (0–23)")
    axes[0].set_ylabel("Proporsi (%)")
    axes[0].set_ylim(0, 100)
    axes[0].legend(title="Severity", loc="upper right", fontsize=8)

    sev_daylight_pct.plot(kind="bar", stacked=True, ax=axes[1], colormap="cividis", width=0.55)
    axes[1].set_title("Proporsi Severity (%) Siang vs Malam", fontsize=11, fontweight="bold")
    axes[1].set_xlabel("Kondisi Cahaya (Sunrise_Sunset)")
    axes[1].set_ylabel("Proporsi (%)")
    axes[1].set_ylim(0, 100)
    axes[1].tick_params(axis="x", rotation=0)
    axes[1].legend(title="Severity", loc="upper right", fontsize=8)

    return _save_figure(fig, output_path)


def plot_top_states_and_cities(
    top_states: pd.DataFrame,
    top_cities: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot Top 10 States and Top 10 Cities by accident count."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    st_sorted = top_states.sort_values("count", ascending=True)
    axes[0].barh(st_sorted["State"], st_sorted["count"], color="#0072B2")
    axes[0].set_title("Top 10 State Berdasarkan Jumlah Kejadian", fontsize=11, fontweight="bold")
    axes[0].set_xlabel("Jumlah Kejadian (baris)")
    axes[0].set_ylabel("State")

    ct_sorted = top_cities.sort_values("count", ascending=True)
    axes[1].barh(ct_sorted["City"], ct_sorted["count"], color="#009E73")
    axes[1].set_title("Top 10 City Berdasarkan Jumlah Kejadian", fontsize=11, fontweight="bold")
    axes[1].set_xlabel("Jumlah Kejadian (baris)")
    axes[1].set_ylabel("City")

    return _save_figure(fig, output_path)


def plot_us_accident_map(
    geo_sample: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot spatial distribution of accidents across the contiguous US."""
    fig, ax = plt.subplots(figsize=(11, 6))
    palette = {1: "#56B4E9", 2: "#0072B2", 3: "#E69F00", 4: "#D55E00"}
    for sev in sorted(geo_sample["Severity"].unique()):
        sub = geo_sample[geo_sample["Severity"] == sev]
        ax.scatter(
            sub["Start_Lng"],
            sub["Start_Lat"],
            s=3,
            alpha=0.25,
            color=palette.get(int(sev), "#333333"),
            label=f"Severity {int(sev)}",
        )
    ax.set_title("Peta Sebaran Geografis Kecelakaan (Subsampel 50.000 Titik)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Longitude (Start_Lng)")
    ax.set_ylabel("Latitude (Start_Lat)")
    ax.set_xlim(-126, -66)
    ax.set_ylim(24, 50)
    ax.legend(markerscale=4, framealpha=0.9)
    return _save_figure(fig, output_path)


def plot_weather_severity_proportions(
    sev_weather_pct: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Plot stacked horizontal bar chart of Severity (%) by weather_category."""
    fig, ax = plt.subplots(figsize=(10, 5.2))
    sev_weather_pct.plot(kind="barh", stacked=True, ax=ax, colormap="cividis", width=0.75)
    ax.set_title("Proporsi Severity (%) Menurut Kategori Cuaca", fontsize=12, fontweight="bold")
    ax.set_xlabel("Proporsi (%)")
    ax.set_ylabel("Kategori Cuaca (weather_category)")
    ax.set_xlim(0, 100)
    ax.legend(title="Severity", bbox_to_anchor=(1.02, 1), loc="upper left")
    return _save_figure(fig, output_path)


def plot_road_features_high_severity(
    road_summary: pd.DataFrame,
    output_path: Path | None = None,
) -> plt.Figure:
    """Compare Severity 3+4 (%) when each road feature is True vs False."""
    top_road = road_summary.head(8).sort_values("high_sev_pct_true", ascending=True)
    y_pos = range(len(top_road))
    height = 0.36

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.barh([y + height / 2 for y in y_pos], top_road["high_sev_pct_true"], height=height, label="Fitur = True", color="#D55E00")
    ax.barh([y - height / 2 for y in y_pos], top_road["high_sev_pct_false"], height=height, label="Fitur = False", color="#0072B2")
    ax.set_yticks(list(y_pos))
    ax.set_yticklabels(top_road["road_feature"])
    ax.set_title("Proporsi Severity Tinggi (3 & 4) Menurut Fitur Jalan", fontsize=12, fontweight="bold")
    ax.set_xlabel("Proporsi Severity 3 & 4 (%)")
    ax.set_ylabel("Fitur Kondisi Jalan")
    ax.legend()
    return _save_figure(fig, output_path)
