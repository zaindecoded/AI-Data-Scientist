import streamlit as st
import pandas as pd
from io import BytesIO
import sys
from pathlib import Path

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from utils.dataset_state import initialize_dataset_state, set_uploaded_dataset

st.set_page_config(page_title="Upload Dataset", layout="wide")
st.title("📤 Upload Dataset")
st.write("Upload your data to start the analysis pipeline.")

API_URL = "http://127.0.0.1:8000"

initialize_dataset_state()

# File uploader
uploaded_file = st.file_uploader(
    "Choose a dataset", 
    type=["csv", "xlsx", "xls", "parquet"],
    help="Supported formats: CSV, Excel, Parquet"
)

if uploaded_file is not None:
    try:
        file_bytes = uploaded_file.getvalue()
        file_buffer = BytesIO(file_bytes)
        suffix = Path(uploaded_file.name).suffix.lower()
        if suffix == ".csv":
            df = pd.read_csv(file_buffer)
        elif suffix in {".xlsx", ".xls"}:
            df = pd.read_excel(file_buffer)
        elif suffix == ".parquet":
            df = pd.read_parquet(file_buffer)
        else:
            raise ValueError("Unsupported file format")
        
        if df is not None:
            changed, revision = set_uploaded_dataset(df, uploaded_file.name, file_bytes)
            if changed:
                st.success(f"Loaded {uploaded_file.name} as dataset revision {revision}. Previous model state was cleared.")
            else:
                st.info(f"Using {uploaded_file.name}, dataset revision {revision}.")
            
            # Display dataset info
            st.subheader("Dataset Overview")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", len(df))
            with col2:
                st.metric("Columns", len(df.columns))
            with col3:
                st.metric("Memory", f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
            
            # Display first rows
            st.subheader("Preview")
            st.dataframe(df.head(10), use_container_width=True)
            
            # Column information
            st.subheader("Column Information")
            col_info = pd.DataFrame({
                'Column': df.columns,
                'Type': df.dtypes.astype(str),
                'Non-Null': df.count().values,
                'Null': df.isnull().sum().values,
            })
            st.dataframe(col_info, use_container_width=True)
            
            # Action buttons
            st.subheader("Next Steps")
            if st.button("✓ Proceed to Validation", use_container_width=True):
                st.info("Dataset is active. Go to 'Data Validation' to check data quality.")
    
    except Exception as e:
        st.error(f"Error loading file: {str(e)}")

else:
    st.info("📌 Upload a dataset to begin the analysis workflow.")
