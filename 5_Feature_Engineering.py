import streamlit as st
import pandas as pd
import numpy as np
import sys
from pathlib import Path

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from utils.dataset_state import dataset_summary, get_active_dataset, initialize_dataset_state, save_engineered_dataset

st.set_page_config(page_title="Feature Engineering", layout="wide")
st.title("⚙️ Feature Engineering")
st.write("Create and save features for the active training dataset.")

initialize_dataset_state()
df, dataset_source = get_active_dataset()
dataset_info = dataset_summary()

if df is None:
    st.warning("⚠ No dataset loaded. Please go to 'Upload Dataset' first.")
else:
    st.caption(
        f"Active source: {dataset_info['name']} · revision {dataset_info['revision']} · {dataset_source} · {df.shape[0]:,} rows × {df.shape[1]:,} columns"
    )
    
    st.subheader("Feature Engineering Options")
    
    # Create tabs for different operations
    tab1, tab2, tab3, tab4 = st.tabs(["Scaling", "Encoding", "Transformations", "Feature Selection"])
    
    with tab1:
        st.write("**Normalize/Scale Numeric Features**")
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        if numeric_cols:
            scaling_method = st.selectbox(
                "Scaling Method",
                ["StandardScaler (mean=0, std=1)", "MinMaxScaler (0-1)", "RobustScaler"]
            )
            
            if st.button("Apply Scaling"):
                try:
                    from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler
                    
                    if "StandardScaler" in scaling_method:
                        scaler = StandardScaler()
                    elif "MinMaxScaler" in scaling_method:
                        scaler = MinMaxScaler()
                    else:
                        scaler = RobustScaler()
                    
                    df_scaled = df.copy()
                    df_scaled[numeric_cols] = scaler.fit_transform(df[numeric_cols])
                    save_engineered_dataset(df_scaled, f"Scaled numeric features with {scaling_method}")
                    st.success("Scaling applied and saved as the active training dataset.")
                    st.dataframe(df_scaled.head(), use_container_width=True)
                except Exception as e:
                    st.error(f"Error applying scaling: {str(e)}")
        else:
            st.info("No numeric columns found.")
    
    with tab2:
        st.write("**Encode Categorical Variables**")
        cat_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        if cat_cols:
            encoding_method = st.selectbox(
                "Encoding Method",
                ["Label Encoding", "One-Hot Encoding"]
            )
            
            if st.button("Apply Encoding"):
                try:
                    from sklearn.preprocessing import LabelEncoder
                    
                    df_encoded = df.copy()
                    
                    if encoding_method == "Label Encoding":
                        le = LabelEncoder()
                        for col in cat_cols:
                            df_encoded[col] = le.fit_transform(df[col].astype(str))
                    else:
                        df_encoded = pd.get_dummies(df, columns=cat_cols, drop_first=True)
                    
                    save_engineered_dataset(df_encoded, f"Encoded categorical features with {encoding_method}")
                    st.success(f"{encoding_method} applied and saved as the active training dataset.")
                    st.write(f"New shape: {df_encoded.shape}")
                    st.dataframe(df_encoded.head(), use_container_width=True)
                except Exception as e:
                    st.error(f"Error applying encoding: {str(e)}")
        else:
            st.info("No categorical columns found.")
    
    with tab3:
        st.write("**Feature Transformations**")
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        selected_col = st.selectbox("Select column to transform", numeric_cols) if numeric_cols else None
        
        if selected_col:
            transform = st.selectbox(
                "Transformation",
                ["Log Transform", "Square Root", "Polynomial (^2)", "Polynomial (^3)"]
            )
            
            if st.button("Apply Transformation"):
                try:
                    df_transformed = df.copy()
                    
                    if transform == "Log Transform":
                        df_transformed[f"{selected_col}_log"] = np.log1p(df[selected_col])
                    elif transform == "Square Root":
                        df_transformed[f"{selected_col}_sqrt"] = np.sqrt(np.abs(df[selected_col]))
                    elif transform == "Polynomial (^2)":
                        df_transformed[f"{selected_col}_sq"] = df[selected_col] ** 2
                    else:
                        df_transformed[f"{selected_col}_cb"] = df[selected_col] ** 3
                    
                    save_engineered_dataset(df_transformed, f"Applied {transform} to {selected_col}")
                    st.success(f"{transform} applied and saved as the active training dataset.")
                    st.dataframe(df_transformed.head(), use_container_width=True)
                except Exception as e:
                    st.error(f"Error applying transformation: {str(e)}")
    
    with tab4:
        st.write("**Feature Selection**")
        st.info("Select top features based on correlation and variance.")
        
        if st.button("Analyze Feature Importance"):
            try:
                numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
                if numeric_cols:
                    variances = df[numeric_cols].var()
                    importance_df = pd.DataFrame({
                        'Feature': variances.index,
                        'Variance': variances.values
                    }).sort_values('Variance', ascending=False)
                    
                    st.subheader("Feature Variance Analysis")
                    st.dataframe(importance_df, use_container_width=True)
            except Exception as e:
                st.error(f"Error analyzing features: {str(e)}")
    
    if st.session_state.engineering_history:
        st.caption("Active transformations: " + " | ".join(st.session_state.engineering_history))
    st.success("Saved features are used automatically by Model Training.")
