import streamlit as st
import pandas as pd

st.title("MLB Bet Tracker")
st.caption("Data from ESPN updates every 30 minutes")

teams = {
    "Baltimore": {"line": 84.5, "type": "over", "current": 12},
    "Detroit": {"line": 85.5, "type": "over", "current": 11},
    "Milwaukee": {"line": 84.5, "type": "over", "current": 10},
    "Kansas City": {"line": 81.5, "type": "over", "current": 9},
    "Minnesota": {"line": 74.5, "type": "under", "current": 8},
    "San Diego": {"line": 85.5, "type": "under", "current": 13}
}

st.subheader("Season Progress")
for team, data in teams.items():
    line = data current = data["current"]
    needed = line - current if data == "over" else current - line
    st.write(f"{team}: {current} wins, needs {needed} more to hit {line}")
