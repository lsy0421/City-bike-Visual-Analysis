"""Build the web version's chart views from the Milestone 3 notebook code.

Each docs/views/qN.html is the same self-contained document the notebook embeds
(milestone4/charts.py `chart_document`: payload + D3 7.9.0 + milestone4/qN.js), so the
web version and the notebook share one code base and show identical, equally interactive views.
milestone4/qN.js is also copied to docs/views/ so each page can display the code that draws it.

    python docs/build_data.py        # needs shapely and IPython (see milestone4/requirements.txt)
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MILESTONE4 = ROOT / "milestone4"
sys.path.insert(0, str(MILESTONE4))

from charts import (DAYS, PERIODS, basemap, chart_document, hourly_departures,  # noqa: E402
                    membership_shares, station_net_flow, window_hotspots)

VIEWS = ROOT / "docs" / "views"
DATA = ROOT / "docs" / "data"


def payloads():
    """The same inputs the notebook passes to embed() for each question."""
    geography = basemap()
    stations, _ = station_net_flow()
    return {
        "q1": hourly_departures(),
        "q2": membership_shares(),
        "q3": {"stations": stations, "geography": geography, "days": DAYS},
        "q4": {"stations": window_hotspots(), "geography": geography, "days": DAYS, "periods": PERIODS},
    }


def main():
    VIEWS.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    for name, payload in payloads().items():
        page = VIEWS / f"{name}.html"
        page.write_text(chart_document(name, payload), encoding="utf-8")
        shutil.copy(MILESTONE4 / f"{name}.js", VIEWS / f"{name}.js")
        print(f"{page.relative_to(ROOT)}: {page.stat().st_size:,} bytes")
    # Exclusion counts for the overview page.
    shutil.copy(ROOT / "manhattan-data" / "data" / "processed" / "audit.json", DATA / "audit.json")


if __name__ == "__main__":
    main()
