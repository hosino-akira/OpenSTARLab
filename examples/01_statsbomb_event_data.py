"""
Example 1: load free StatsBomb open data (2022 FIFA World Cup) and
convert it to OpenSTARLab's unified event format (UIED).

Run from the project root:
    .venv\\Scripts\\python examples\\01_statsbomb_event_data.py      (Windows)
    .venv/bin/python examples/01_statsbomb_event_data.py            (macOS / Linux)

Outputs go to outputs/ (git-ignored).
"""
from pathlib import Path
import warnings

from statsbombpy import sb
from preprocessing import Event_data

warnings.filterwarnings("ignore")  # statsbombpy warns about missing credentials for open data

OUT = Path(__file__).resolve().parent.parent / "outputs"
OUT.mkdir(exist_ok=True)

# 1. Pick a match. competition_id=43 / season_id=106 is the 2022 World Cup (free).
matches = sb.matches(competition_id=43, season_id=106)
match = matches.iloc[0]
match_id = int(match.match_id)
print(f"Match {match_id}: {match.home_team} vs {match.away_team} ({match.match_date})")

# 2. Load raw StatsBomb events through OpenSTARLab's loader.
raw = Event_data(data_provider="statsbomb", statsbomb_match_id=match_id).load_data()
print(f"Raw events: {raw.shape[0]} rows x {raw.shape[1]} columns")
raw.to_csv(OUT / f"statsbomb_{match_id}_raw.csv", index=False)

# 3. Convert to UIED (Unified and Integrated Event Data), the format the
#    Event modeling package trains on.
uied = Event_data(data_provider="statsbomb", statsbomb_match_id=match_id,
                  preprocess_method="UIED").preprocessing()
print(f"UIED events: {uied.shape[0]} rows x {uied.shape[1]} columns")
print(uied.head(10).to_string())
uied.to_csv(OUT / f"statsbomb_{match_id}_UIED.csv", index=False)

# 4. Plot where each team's actions start (UIED pitch: 105 x 68 m).
#    (preprocessing.plot_row_soccer needs tracking data with a "home_side"
#    column, so it does not work on plain StatsBomb event data.)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
for ax, (team_flag, name) in zip(axes, [(1, match.home_team), (0, match.away_team)]):
    d = uied[(uied["home_team"] == team_flag) & (uied["action"] != "_")]
    ax.plot([0, 105, 105, 0, 0], [0, 0, 68, 68, 0], color="black", lw=1)
    ax.axvline(52.5, color="black", lw=0.7)
    for action, color in [("short_pass", "tab:blue"), ("carry", "tab:green"),
                          ("high_pass", "tab:orange"), ("shot", "tab:red")]:
        a = d[d["action"] == action]
        ax.scatter(a["start_x"], a["start_y"], s=8 if action != "shot" else 40,
                   c=color, alpha=0.5 if action != "shot" else 1, label=f"{action} ({len(a)})")
    ax.set_title(f"{name}")
    ax.set_xlim(-2, 107); ax.set_ylim(70, -2); ax.set_aspect("equal")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.3), ncol=4, fontsize=8)
fig.suptitle(f"Action start locations (UIED) - match {match_id}")
fig.tight_layout()
png = OUT / f"statsbomb_{match_id}_actions.png"
fig.savefig(png, dpi=120, bbox_inches="tight")
print(f"Saved CSVs and {png.name} to {OUT}")
