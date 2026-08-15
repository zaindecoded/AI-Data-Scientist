# Multi Agent AI Data Scientist

This project is a full-stack starter for a multi agent data science platform that follows the workflow below:

1. Data Engineer cleans and validates the dataset.
2. EDA Agent summarizes distributions and quality issues.
3. Feature Engineering Agent creates derived features.
4. Model Selection Agent evaluates candidate algorithms.
5. Hyperparameter Agent tunes the best-performing model.
6. Evaluation Agent scores the final model.
7. Explainability Agent extracts feature importance.
8. Report Writer Agent assembles the business narrative.
9. Dashboard Generator produces a visual summary.

## Stack

- Python
- Pandas
- Scikit-learn / XGBoost / LightGBM
- Optuna
- MLflow
- FastAPI
- Streamlit
- LangGraph or CrewAI
- OpenAI-compatible LLM

## Project Structure

```text
backend/
  app/
    agents/
    services/
    __init__.py
    config.py
    main.py
    models.py
    orchestrator.py
frontend/
  streamlit_app.py
requirements.txt
README.md
```

## API

- `GET /health`
- `POST /run-pipeline`

## Notes

The code is designed as an extensible starter. It can be upgraded with real LLM tool-calling, vector search, PostgreSQL storage, and a more advanced LangGraph graph definition as your system grows.
