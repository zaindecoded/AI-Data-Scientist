import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

st.set_page_config(page_title="Experiments", layout="wide")
st.title("🧪 Experiments")
st.write("Track and manage MLflow experiments and model runs.")

st.subheader("Active Experiments")

# Sample experiment data
experiments = {
    'Experiment Name': ['Baseline Model', 'Feature Selection', 'Hyperparameter Tuning', 'Ensemble Methods'],
    'Run ID': ['run_001', 'run_002', 'run_003', 'run_004'],
    'Status': ['Completed', 'Completed', 'Running', 'Queued'],
    'Model': ['Logistic Regression', 'Random Forest', 'XGBoost', 'Voting Ensemble'],
    'Best Metric': [0.8723, 0.8945, 0.9087, 'TBD'],
    'Duration (s)': [45, 78, 120, '-'],
    'Start Time': [
        datetime.now() - timedelta(hours=2),
        datetime.now() - timedelta(hours=1),
        datetime.now() - timedelta(minutes=30),
        'Pending'
    ]
}

df_experiments = pd.DataFrame(experiments)

# Display experiments table
st.dataframe(df_experiments, use_container_width=True)

# Create new experiment
st.subheader("Start New Experiment")

col1, col2 = st.columns(2)

with col1:
    exp_name = st.text_input("Experiment Name", value="New Experiment")
    model_type = st.selectbox("Model Type", ["Logistic Regression", "Random Forest", "XGBoost", "SVM", "Neural Network"])

with col2:
    params = st.text_area(
        "Parameters (JSON format)",
        value='{\"n_estimators\": 100, \"max_depth\": 10}'
    )
    tags = st.text_input("Tags (comma-separated)", value="experiment, test")

if st.button("🚀 Start Experiment", use_container_width=True):
    st.success(f"✓ Experiment '{exp_name}' started with ID: run_{np.random.randint(1000, 9999)}")
    st.info("This experiment will be tracked in MLflow. Check the leaderboard to view results.")

# Experiment comparison
st.subheader("Experiment Comparison")

selected_runs = st.multiselect(
    "Select runs to compare",
    df_experiments['Run ID'].tolist(),
    default=['run_001', 'run_002']
)

if selected_runs:
    comparison_df = df_experiments[df_experiments['Run ID'].isin(selected_runs)][
        ['Experiment Name', 'Run ID', 'Model', 'Best Metric', 'Status']
    ]
    st.dataframe(comparison_df, use_container_width=True)

st.success("✓ Use this section to track and compare all your ML experiments!")
