import streamlit as st
import sys
from pathlib import Path
from io import BytesIO
import pandas as pd

FRONTEND_DIR = Path(__file__).resolve().parent
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from components.theme import apply_theme, page_header
from utils.dataset_state import initialize_dataset_state, set_uploaded_dataset

st.set_page_config(page_title="AI Data Scientist", page_icon="📊", layout="wide")
apply_theme()
initialize_dataset_state()

page_header(
    "Workspace overview",
    "Multi-Agent AI Data Scientist",
    "Validate data, train models, and turn the results into a decision-ready report.",
)

with st.sidebar:
    st.markdown("### AI Data Scientist")
    st.caption("Analysis workspace")
    st.markdown("#### Workflow")
    steps = [
        "Validation",
        "Cleaning",
        "EDA",
        "Feature Engineering",
        "Problem Detection",
        "Training",
        "Optimization",
        "Evaluation",
        "Explainability",
        "Reporting",
    ]
    for index, step in enumerate(steps, start=1):
        st.markdown(f"{index:02d}  {step}")

st.markdown('<div class="section-label">Data source</div>', unsafe_allow_html=True)
uploaded_file = st.file_uploader("Upload a CSV, Excel, or Parquet file", type=["csv", "xlsx", "xls", "parquet"])

if uploaded_file is not None:
    try:
        file_bytes = uploaded_file.getvalue()
        suffix = Path(uploaded_file.name).suffix.lower()
        file_buffer = BytesIO(file_bytes)
        if suffix == ".csv":
            dataframe = pd.read_csv(file_buffer)
        elif suffix in {".xlsx", ".xls"}:
            dataframe = pd.read_excel(file_buffer)
        elif suffix == ".parquet":
            dataframe = pd.read_parquet(file_buffer)
        else:
            raise ValueError("Unsupported file format")
        changed, revision = set_uploaded_dataset(dataframe, uploaded_file.name, file_bytes)
        message = "loaded" if changed else "already active"
        st.success(f"{uploaded_file.name} is {message} as dataset revision {revision}.")
        st.caption(f"{dataframe.shape[0]:,} rows × {dataframe.shape[1]:,} columns")
    except Exception as error:
        st.error(f"Could not load dataset: {error}")

st.markdown('<div class="section-label">Pipeline status</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
col1.metric("Validation", "Ready", "No blocking checks")
col2.metric("Model", "Baseline", "Awaiting training")
col3.metric("Report", "Draft", "Ready to configure")
