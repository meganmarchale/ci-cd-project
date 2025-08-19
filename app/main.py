import streamlit as st
import os

# The environment will be passed in as ENV_NAME (dev, qa, prod)
env = os.getenv("ENV_NAME", "dev").lower()

if env == "dev":
    st.set_page_config(page_title="Dev Environment")
    st.markdown("<body style='background-color: lightgreen;'>", unsafe_allow_html=True)
    st.title("🚀 Dev Environment")
    st.write("This is the development version of the app.")

elif env == "qa":
    st.set_page_config(page_title="QA Environment")
    st.markdown("<body style='background-color: khaki;'>", unsafe_allow_html=True)
    st.title("🧪 QA Environment")
    st.write("This is the QA version of the app.")

else:  # prod
    st.set_page_config(page_title="Production Environment")
    st.markdown("<body style='background-color: lightcoral;'>", unsafe_allow_html=True)
    st.title("🏭 Production Environment")
    st.write("This is the production version of the app.")


"""import streamlit as st
import pandas as pd

# Load data
players = pd.read_csv("data/players.csv")
matches = pd.read_csv("data/matches.csv")

# Sidebar navigation
page = st.sidebar.radio("Navigation", ["Agenda", "Players", "Analytics"])

# ----- AGENDA -----
if page == "Agenda":
    st.title("📅 Match Agenda")
    st.dataframe(matches)

    # Filter by competition
    competition = st.selectbox("Filter by competition", ["All"] + matches["competition"].unique().tolist())
    if competition != "All":
        st.dataframe(matches[matches["competition"] == competition])

# ----- PLAYERS -----
elif page == "Players":
    st.title("🏀 Player Roster")
    player = st.selectbox("Select a player", players["name"].tolist())

    p = players[players["name"] == player].iloc[0]
    st.subheader(p["name"])
    st.write(f"**Position:** {p['position']}")
    st.write(f"**Age:** {p['age']}")
    st.write(f"**Club:** {p['club']}")

# ----- ANALYTICS -----
elif page == "Analytics":
    st.title("📊 Team Analytics")

    # Win/Loss ratio
    results = matches[matches["result"].notna()]
    wins = results["result"].str.contains("W").sum()
    losses = results["result"].str.contains("L").sum()

    st.metric("Wins", wins)
    st.metric("Losses", losses)

    # Plot results by competition
    st.bar_chart(results.groupby("competition").size())
"""