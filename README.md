import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.title("🏟️ My MLB Bet Tracker")
st.caption("Orioles • Twins • Brewers • Padres • Royals • Tigers")

teams = ["Orioles", "Twins", "Brewers", "Padres", "Royals", "Tigers" "Baltimore Orioles", "Minnesota Twins", "Milwaukee Brewers", "San Diego Padres", "Kansas City Royals", "Detroit Tigers"]

st.subheader("Your Season Win Totals")
cols = st.columns(6)
targets =for i, team in enumerate(teams):
    with cols :
        targets = st.number_input(team, value=85.5, step=0.5)

@st.cache_data(ttl=1800)
def get_records():
    try:
        data = requests.get("https://site.api.espn.com/apis/site/v2/sports/baseball/mlb/standings").json()
        records = for group in data.get("standings", {}).get("groups", []):
            for entry in group.get("standings", {}).get("entries", []):
                name = entry.get("team", {}).get("displayName", "")
                if name in full_names:
                    stats = entry.get("stats", [])
                    wins = next((s for s in stats if s.get("name") == "wins"), 0)
                    losses = next((s for s in stats if s.get("name") == "losses"), 0)
                    records = f"{int(wins)}-{int(losses)}"
        return records
    except:
        return
records = get_records()

data = []
for i, full in enumerate(full_names):
    team = teams rec = records.get(full, "0-0")
    wins = int(rec.split("-")[0])
    target = targets gp = wins + int(rec.split("-")[1])
    pace = round(wins / gp * 162, 1) if gp > 0 else wins * 2
    status = "✅ ON PACE" if pace >= target else "❌ BEHIND PACE"
    data.append( )

df = pd.DataFrame(data, columns= )
st.dataframe(df, use_container_width=True, hide_index=True)

st.caption("Data from ESPN • Updates every 30 minutes")
teams = {
    "Baltimore": {"line": 84.5, "type": "over", "current": 12},
    "Detroit": {"line": 85.5, "type": "over", "current": 11},
    "Milwaukee": {"line": 84.5, "type": "over", "current": 10},
    "Kansas City": {"line": 81.5, "type": "over", "current": 9},
    "Minnesota": {"line": 74.5, "type": "under", "current": 8},
    "San Diego": {"line": 85.5, "type": "under", "current": 13}
}

st.subheader("Season Progress Tracker")
for team, data in teams.items():
    wins
