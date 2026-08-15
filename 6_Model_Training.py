import streamlit as st
import pandas as pd
import numpy as np
import sys
from pathlib import Path

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from utils.dataset_state import dataset_summary, get_active_dataset, initialize_dataset_state

st.set_page_config(page_title="Model Training", layout="wide")
st.title("🤖 Model Training")
st.write("Select and train machine learning models on your active dataset.")

initialize_dataset_state()
df, dataset_source = get_active_dataset()
dataset_info = dataset_summary()

if df is None:
    st.warning("⚠ No dataset loaded. Please go to 'Upload Dataset' first.")
else:
    revision = st.session_state.dataset_revision
    st.caption(
        f"Training source: {dataset_info['name']} · revision {revision} · {dataset_source} · {df.shape[0]:,} rows × {df.shape[1]:,} columns"
    )
    
    st.subheader("Model Configuration")
    
    # Model selection
    col1, col2 = st.columns(2)
    
    with col1:
        problem_type = st.radio("Problem Type", ["Classification", "Regression"], key=f"training_problem_{revision}")
    
    with col2:
        if problem_type == "Classification":
            model_name = st.selectbox(
                "Select Model",
                ["Logistic Regression", "Random Forest Classifier", "XGBoost Classifier"],
                key=f"training_model_{revision}",
            )
        else:
            model_name = st.selectbox(
                "Select Model",
                ["Linear Regression", "Random Forest Regressor", "XGBoost Regressor"],
                key=f"training_model_{revision}",
            )
    
    # Target variable selection
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    all_cols = df.columns.tolist()
    
    target = st.selectbox("Select Target Variable", all_cols, key=f"training_target_{revision}")
    
    # Feature selection
    feature_cols = [col for col in all_cols if col != target]
    selected_features = st.multiselect(
        "Select Features",
        feature_cols,
        default=feature_cols[:min(5, len(feature_cols))],
        key=f"training_features_{revision}",
    )
    
    if st.button("🚀 Train Model", use_container_width=True, key=f"train_model_{revision}"):
        try:
            # Import sklearn modules only when needed
            from sklearn.model_selection import train_test_split
            from sklearn.linear_model import LinearRegression, LogisticRegression
            from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
            from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, mean_squared_error, r2_score
            
            # Prepare data
            if not selected_features:
                st.error("Select at least one feature before training.")
                st.stop()

            X = df[selected_features].copy()
            y = df[target].copy()
            
            # Handle missing values
            X = X.fillna(X.mean(numeric_only=True))
            y = y.fillna(y.mean(numeric_only=True)) if y.dtype in ['float64', 'int64'] else y.fillna(y.mode()[0])
            
            # Convert categorical to numeric and handle dates
            for col in X.columns:
                if X[col].dtype == 'object':
                    # Try to convert to numeric, if fails use factorize
                    try:
                        X[col] = pd.to_numeric(X[col], errors='coerce')
                        X[col] = X[col].fillna(X[col].mean())
                    except:
                        # Use label encoding for categorical columns
                        X[col] = pd.factorize(X[col].astype(str))[0]
            
            # Convert target variable if needed
            if y.dtype == 'object':
                try:
                    y = pd.to_numeric(y, errors='coerce')
                    y = y.fillna(y.mean())
                except:
                    y = pd.factorize(y.astype(str))[0]
            
            # Remove any remaining NaN values
            mask = ~(X.isna().any(axis=1) | pd.isna(y))
            X = X[mask]
            y = y[mask]
            
            if len(X) == 0:
                st.error("No valid data after preprocessing. Please check your features and target variable.")
            else:
                # Train-test split
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.2, random_state=42
                )
                
                # Train model
                with st.spinner(f"Training {model_name}..."):
                    if model_name == "Logistic Regression":
                        model = LogisticRegression(max_iter=1000)
                    elif model_name == "Random Forest Classifier":
                        model = RandomForestClassifier(n_estimators=100, random_state=42)
                    elif model_name == "Linear Regression":
                        model = LinearRegression()
                    else:
                        model = RandomForestRegressor(n_estimators=100, random_state=42)
                    
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)
                
                # Display results
                st.success(f"✓ Model trained successfully!")
                st.session_state.training_result = {
                    "dataset_revision": revision,
                    "dataset_name": dataset_info["name"],
                    "model_name": model_name,
                    "features": selected_features,
                }
                
                # Metrics
                st.subheader("Model Performance")
                
                if problem_type == "Classification":
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Accuracy", f"{accuracy_score(y_test, y_pred):.4f}")
                    with col2:
                        st.metric("Precision", f"{precision_score(y_test, y_pred, zero_division=0):.4f}")
                    with col3:
                        st.metric("Recall", f"{recall_score(y_test, y_pred, zero_division=0):.4f}")
                    with col4:
                        st.metric("F1-Score", f"{f1_score(y_test, y_pred, zero_division=0):.4f}")
                else:
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("R² Score", f"{r2_score(y_test, y_pred):.4f}")
                    with col2:
                        st.metric("RMSE", f"{np.sqrt(mean_squared_error(y_test, y_pred)):.4f}")
                    with col3:
                        st.metric("MAE", f"{np.mean(np.abs(y_test - y_pred)):.4f}")
                
                # Feature importance (if available)
                if hasattr(model, 'feature_importances_'):
                    st.subheader("Feature Importance")
                    importance_df = pd.DataFrame({
                        'Feature': selected_features,
                        'Importance': model.feature_importances_
                    }).sort_values('Importance', ascending=False)
                    
                    st.dataframe(importance_df, use_container_width=True)
                
                st.info("✓ Model training complete! Check the Model Leaderboard for comparisons.")
        
        except Exception as e:
            st.error(f"Error during training: {str(e)[:200]}")
