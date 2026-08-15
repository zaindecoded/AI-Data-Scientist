import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="EDA", layout="wide")
st.title("📊 Exploratory Data Analysis")
st.write("Visual insights and statistical summaries of your dataset.")

if 'uploaded_data' not in st.session_state or st.session_state.uploaded_data is None:
    st.warning("⚠ No dataset loaded. Please go to 'Upload Dataset' first.")
else:
    df = st.session_state.uploaded_data
    
    st.subheader("Statistical Summary")
    st.dataframe(df.describe(), use_container_width=True)
    
    # Numeric columns visualization
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if numeric_cols:
        st.subheader("Numeric Columns Distribution")
        selected_col = st.selectbox("Select column to analyze", numeric_cols)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Histogram**")
            try:
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.hist(df[selected_col].dropna(), bins=30, edgecolor='black', alpha=0.7)
                ax.set_xlabel(selected_col)
                ax.set_ylabel('Frequency')
                ax.set_title(f'Distribution of {selected_col}')
                st.pyplot(fig)
            except Exception as e:
                st.error(f"Error creating histogram: {str(e)}")
        
        with col2:
            st.write("**Box Plot**")
            try:
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.boxplot(df[selected_col].dropna())
                ax.set_ylabel(selected_col)
                ax.set_title(f'Box Plot of {selected_col}')
                st.pyplot(fig)
            except Exception as e:
                st.error(f"Error creating box plot: {str(e)}")
    
    # Correlation heatmap
    if len(numeric_cols) > 1:
        st.subheader("Correlation Matrix")
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            fig, ax = plt.subplots(figsize=(10, 8))
            corr = df[numeric_cols].corr()
            sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, ax=ax)
            st.pyplot(fig)
        except Exception as e:
            st.error(f"Error creating heatmap: {str(e)}")
    
    # Categorical analysis
    cat_cols = df.select_dtypes(include=['object']).columns.tolist()
    if cat_cols:
        st.subheader("Categorical Analysis")
        selected_cat = st.selectbox("Select categorical column", cat_cols)
        
        value_counts = df[selected_cat].value_counts()
        
        try:
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots(figsize=(10, 6))
            value_counts.head(10).plot(kind='barh', ax=ax)
            ax.set_xlabel('Count')
            ax.set_title(f'Top 10 Values in {selected_cat}')
            st.pyplot(fig)
        except Exception as e:
            st.error(f"Error creating bar chart: {str(e)}")
        
        st.subheader(f"Value Counts: {selected_cat}")
        st.dataframe(value_counts, use_container_width=True)
    
    st.success("✓ EDA complete! Continue to Feature Engineering.")
