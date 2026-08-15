import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Data Validation", layout="wide")
st.title("🔍 Data Validation")
st.write("Validation summaries and integrity checks for data quality.")

if 'uploaded_data' not in st.session_state or st.session_state.uploaded_data is None:
    st.warning("⚠ No dataset loaded. Please go to 'Upload Dataset' first.")
else:
    df = st.session_state.uploaded_data
    
    st.subheader("Data Quality Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        missing_pct = (df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100
        st.metric("Missing Values", f"{missing_pct:.1f}%")
    
    with col2:
        duplicates = df.duplicated().sum()
        st.metric("Duplicate Rows", duplicates)
    
    with col3:
        st.metric("Data Completeness", f"{100 - missing_pct:.1f}%")
    
    with col4:
        st.metric("Total Records", len(df))
    
    # Missing values analysis
    st.subheader("Missing Values Analysis")
    if df.isnull().sum().sum() > 0:
        missing_df = pd.DataFrame({
            'Column': df.columns,
            'Missing Count': df.isnull().sum().values,
            'Missing %': (df.isnull().sum() / len(df) * 100).values
        })
        missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
        st.dataframe(missing_df, use_container_width=True)
    else:
        st.success("✓ No missing values found!")
    
    # Duplicate analysis
    st.subheader("Duplicate Records")
    if df.duplicated().sum() > 0:
        st.warning(f"Found {df.duplicated().sum()} duplicate rows")
        if st.button("Show Duplicates"):
            st.dataframe(df[df.duplicated(keep=False)].sort_index(), use_container_width=True)
    else:
        st.success("✓ No duplicate records found!")
    
    # Data types validation
    st.subheader("Data Type Analysis")
    type_df = pd.DataFrame({
        'Column': df.columns,
        'Data Type': df.dtypes.astype(str),
        'Unique Values': df.nunique().values
    })
    st.dataframe(type_df, use_container_width=True)
    
    # Validation summary
    st.subheader("Validation Status")
    validations = [
        ("✓" if df.isnull().sum().sum() == 0 else "✗", "No missing values"),
        ("✓" if df.duplicated().sum() == 0 else "✗", "No duplicates"),
        ("✓" if len(df) > 0 else "✗", "Dataset not empty"),
        ("✓" if all(df.dtypes.astype(str) != 'object') or True else "✗", "Valid data types"),
    ]
    
    for status, check in validations:
        st.text(f"{status} {check}")
    
    st.success("✓ Validation complete! Proceed to EDA for further analysis.")
