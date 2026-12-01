"""Shared settings for the Step 3 notebooks: file locations, chart colors and style, and dataset loading.

00_data_preparation.ipynb creates data/step3_dataset.csv; each chart notebook (01 to 09) loads it with
load_dataset() and draws one chart with the style set by apply_chart_style().
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

STEP3_DIR = Path(__file__).resolve().parent
PROJECT_DIR = STEP3_DIR.parent
STEP2_DIR = PROJECT_DIR / "step2" / "output"
RAW_DIR = PROJECT_DIR / "data" / "olist"
CHART_DIR = STEP3_DIR / "charts"
DATA_DIR = STEP3_DIR / "data"
DATASET_PATH = DATA_DIR / "step3_dataset.csv"

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
STAGES = {
    "approval_days": "Payment approval\n(purchase to approved)",
    "handling_days": "Seller handling\n(approved to carrier)",
    "transit_days": "Carrier transit\n(carrier to customer)",
}

# Colors checked for color-vision deficiency: blue for a single series, then orange and aqua
# for a second and third series; red only for "late". Text stays in neutral grays.
BLUE = "#2a78d6"
LIGHT_BLUE = "#86b6ef"
DARK_BLUE = "#1c5cab"
ORANGE = "#eb6834"
AQUA = "#1baf7a"
RED = "#d03b3b"
INK = "#0b0b0b"
INK_SECONDARY = "#52514e"
GRID = "#e1e0d9"

# Columns of step3_dataset.csv that hold dates and times.
DATASET_DATE_COLUMNS = [
    "order_purchase_timestamp",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
    "order_approved_at",
    "purchase_month",
]


def apply_chart_style() -> None:
    """Set the Matplotlib style shared by all nine charts."""
    # Start from Matplotlib's defaults so an editor's plot theme (e.g. a dark IDE theme) cannot
    # change the charts, then pin a white background: the dark text colors below assume one.
    plt.style.use("default")
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "text.color": INK,
        "figure.dpi": 110,
        "savefig.dpi": 150,
        "savefig.bbox": "tight",
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
        "font.size": 11,
        "axes.titlesize": 11,
        "axes.titlelocation": "left",
        "axes.titlecolor": INK_SECONDARY,
        "axes.labelsize": 11,
        "axes.labelcolor": INK_SECONDARY,
        "axes.edgecolor": "#c3c2b7",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": INK_SECONDARY,
        "ytick.color": INK_SECONDARY,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.frameon": False,
        "legend.fontsize": 10,
    })


def add_titles(fig, ax, title: str, subtitle: str) -> None:
    """Bold headline stating the finding, with a gray subtitle describing what is plotted."""
    fig.suptitle(title, x=0.01, ha="left", fontsize=15, fontweight="bold", color=INK)
    ax.set_title(subtitle, pad=10)


def save_chart(fig, file_name: str) -> None:
    """Save a chart as a PNG in step3/charts/."""
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    path = CHART_DIR / file_name
    fig.savefig(path)
    print(f"Saved {path.relative_to(PROJECT_DIR)}")


def load_dataset() -> pd.DataFrame:
    """Read step3_dataset.csv and restore the data types that a CSV file cannot store."""
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"{DATASET_PATH} not found. Run 00_data_preparation.ipynb first to create it.")
    data = pd.read_csv(
        DATASET_PATH,
        parse_dates=DATASET_DATE_COLUMNS,
        # ZIP prefixes are codes, not numbers: text keeps leading zeros (e.g. "05580").
        dtype={"customer_zip_code_prefix": str, "delay_days": "Int64", "is_late": "boolean"},
        float_precision="round_trip",  # read every number back exactly as it was written
    )
    data["purchase_weekday"] = pd.Categorical(data["purchase_weekday"], categories=WEEKDAYS, ordered=True)
    return data
