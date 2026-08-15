import streamlit as st
import requests
import pandas as pd
import sys
from pathlib import Path

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from components.theme import apply_theme, page_header

st.set_page_config(page_title="Dashboard", layout="wide")
apply_theme()
page_header(
    "Operations dashboard",
    "Analysis control center",
    "Monitor data readiness, model progress, and the next action in your workflow.",
)

# API base URL
API_URL = "http://127.0.0.1:8000"

try:
    health = requests.get(f"{API_URL}/health", timeout=2).json()
    st.markdown(f'<div class="status-strip">API service connected · {health["status"].upper()}</div>', unsafe_allow_html=True)
except Exception:
    st.markdown('<div class="status-strip warn">API service is offline · You can still configure a local report.</div>', unsafe_allow_html=True)

st.markdown('<div class="section-label">Current workflow</div>', unsafe_allow_html=True)
workflow_summary, workflow_action = st.columns([3, 1])
with workflow_summary:
    st.progress(0.18, text="1 of 6 stages complete · Upload a dataset to begin validation")
with workflow_action:
    if st.button("Open data upload", icon=":material/upload_file:", use_container_width=True):
        st.switch_page("pages/2_Upload_Dataset.py")

stages = [
    ("01", "Data validation", "Ready to run", "Ready"),
    ("02", "Exploratory analysis", "Waiting for validated data", "Queued"),
    ("03", "Feature engineering", "Create training features", "Queued"),
    ("04", "Model training", "Select and compare candidates", "Queued"),
]

for column, (step, name, detail, state) in zip(st.columns(4), stages):
    with column:
        st.markdown(
            f'<div class="workflow-item"><div class="step">Stage {step} · {state}</div><div class="name">{name}</div><div class="detail">{detail}</div></div>',
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-label">Workspace metrics</div>', unsafe_allow_html=True)
metric_cols = st.columns(4)

with metric_cols[0]:
    st.metric("Datasets", "0", "Upload required")
with metric_cols[1]:
    st.metric("Features", "0", "Awaiting profile")
with metric_cols[2]:
    st.metric("Models", "0", "No active run")
with metric_cols[3]:
    st.metric("Reports", "0", "Ready to configure")

activity_column, chart_column = st.columns([1.05, 1.45])
with activity_column:
    st.markdown('<div class="section-label">Activity</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="activity-item"><strong>Workspace initialized</strong><span>Start by uploading a CSV, Excel, or Parquet source.</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="activity-item"><strong>Validation is ready</strong><span>Quality checks will run as soon as data is available.</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="activity-item"><strong>Reporting is available</strong><span>Choose a report type and generate a decision brief.</span></div>',
        unsafe_allow_html=True,
    )

with chart_column:
    st.markdown('<div class="section-label">Pipeline throughput</div>', unsafe_allow_html=True)
    throughput = pd.DataFrame(
        {"Runs": [0, 0, 0, 0, 0, 0]},
        index=["Validate", "Explore", "Features", "Train", "Evaluate", "Report"],
    )
    st.bar_chart(throughput, color="#087e8b", height=215)
