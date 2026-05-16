"""Run: streamlit run dashboard.py"""
import json, os
import pandas as pd
import streamlit as st

LOG = os.environ.get("RUN_LOG", "runs.jsonl")

def load():
    if not os.path.exists(LOG):
        return pd.DataFrame(columns=["ts","agent","tokens","cost_usd","status"])
    rows = [json.loads(l) for l in open(LOG) if l.strip()]
    return pd.DataFrame(rows)

st.set_page_config(page_title="Agent Monitor", layout="wide")
st.title("🤖 Agent Monitoring Dashboard")
df = load()
if df.empty:
    st.info(f"No runs yet. Append JSON lines to {LOG} with keys "
            "ts, agent, tokens, cost_usd, status.")
else:
    c1, c2, c3 = st.columns(3)
    c1.metric("Runs", len(df))
    c2.metric("Total cost $", round(df["cost_usd"].astype(float).sum(), 4))
    c3.metric("Errors", int((df["status"] != "ok").sum()))
    st.subheader("Cost by agent")
    st.bar_chart(df.groupby("agent")["cost_usd"].sum())
    st.subheader("Runs")
    st.dataframe(df, use_container_width=True)
