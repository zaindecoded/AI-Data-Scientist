import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Model Leaderboard", layout="wide")
st.title("🏆 Model Leaderboard")
st.write("Compare model performance and track experiment results.")

st.subheader("Trained Models")

# Sample leaderboard data
leaderboard_data = {
    'Model': ['Random Forest', 'Logistic Regression', 'XGBoost', 'Baseline'],
    'Algorithm': ['Random Forest', 'Logistic Regression', 'XGBoost', 'Decision Tree'],
    'Accuracy': [0.8945, 0.8723, 0.9124, 0.7856],
    'Precision': [0.8876, 0.8612, 0.9087, 0.7654],
    'Recall': [0.8956, 0.8834, 0.9134, 0.8012],
    'F1-Score': [0.8916, 0.8722, 0.9110, 0.7832],
    'Training Time (s)': [45.23, 12.45, 78.56, 3.21],
    'Status': ['🌟 Best', '📋 Good', '📋 Good', 'Baseline'],
    'Best Metric': [0.9124, 0.8723, 0.9110, 0.7856],
}

df_leaderboard = pd.DataFrame(leaderboard_data)

# Display leaderboard
st.dataframe(
    df_leaderboard.style.highlight_max(axis=0, subset=['Accuracy', 'F1-Score']),
    use_container_width=True
)

# Sorting and filtering
st.subheader("Sort and Filter")
col1, col2 = st.columns(2)

with col1:
    sort_by = st.selectbox(
        "Sort by",
        ['Accuracy', 'Precision', 'Recall', 'F1-Score', 'Training Time (s)']
    )

with col2:
    ascending = st.checkbox("Ascending order", value=False)

# Sort the leaderboard
df_sorted = df_leaderboard.sort_values(by=sort_by, ascending=ascending)
st.dataframe(df_sorted, use_container_width=True)

# Comparison chart
st.subheader("Performance Comparison")

try:
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(10, 6))
    metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
    for idx, model in enumerate(df_leaderboard['Model'].head(3)):
        values = df_leaderboard[df_leaderboard['Model'] == model][metrics].values[0]
        ax.plot(metrics, values, marker='o', label=model, linewidth=2)

    ax.set_ylabel('Score')
    ax.set_title('Model Performance Comparison')
    ax.legend()
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)
except Exception as e:
    st.error(f"Error creating chart: {str(e)}")

st.success("✓ Top performing model: " + df_leaderboard.loc[df_leaderboard['Accuracy'].idxmax(), 'Model'])
