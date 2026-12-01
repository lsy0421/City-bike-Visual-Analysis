# Milestone 4 Q1–Q4

This folder is the Milestone 4 version of the notebook and D3 views. It started as a copy of [milestone3/](../milestone3/), which is kept exactly as submitted for Milestone 3. The changes are listed in [milestones/m4.md](../milestones/m4.md).

The primary deliverable is the [web version](https://lsy0421.github.io/City-bike-Visual-Analysis/). It embeds these D3 views (`q1.js`–`q4.js`) and needs no installation. This notebook is the reproducible version.

Open [team17-m4.ipynb](team17-m4.ipynb) in JupyterLab. For each research question, the notebook states the question, shows the D3 view and its code, and describes what the view shows. The notebook preview on GitHub shows the code and the text, but the charts are interactive only when you run the notebook in Jupyter.

From the repository root, using Python 3.12:

```sh
python3.12 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
python -m pip install -r milestone4/requirements.txt
python -m jupyter lab milestone4/team17-m4.ipynb
```

Then select **Kernel → Restart Kernel and Run All Cells**. The notebook reads the existing [Manhattan aggregates and boundary](../manhattan-data/README.md) and embeds its local copy of D3 7.9.0.

- **Q1** compares ordinary weekdays and weekends. Hover over the lines or move the hour slider to see the counts, number of days and trips per day. Click a legend entry to show or hide a series.
- **Q2** shows each rider group's hourly share of departures. Members and casual riders are in two panels that use the same percentage scale. Hover over a panel or move the hour slider to compare the shares and the trip counts behind them.
- **Q3** uses the same geographic extent, symbol sizes and selected station on both maps. Click a station or pick it from the drop-down menu to compare its arrivals, departures and net flow. Some stations have more than one ID. Before calculating daily rates, the loader combines the counts of IDs that differ only by a trailing zero, provided the station names match and the coordinates are within two metres.
- **Q4** shows departures per day in three-hour windows (07:00, 11:00, 16:00). It has six maps with the Q3 extent and one size scale. Click a station or pick it from the drop-down menu to outline it on every map and list its six values. It combines station IDs the same way as Q3.

[charts.py](charts.py) holds the chart inputs, the HTML embedding and `show_code`. The D3 code is in [q1.js](q1.js), [q2.js](q2.js), [q3.js](q3.js) and [q4.js](q4.js). After changing them, rebuild the web version with `python docs/build_data.py`.
