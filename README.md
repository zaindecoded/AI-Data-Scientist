# Multi-Agent AI Data Scientist

This project is a full-stack starter for a multi-agent data science platform that follows the workflow below:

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
- Pandas / Polars / DuckDB
- Scikit-learn / XGBoost / LightGBM
- Optuna
- MLflow
- FastAPI
- Streamlit
- LangGraph or CrewAI
- OpenAI-compatible LLM
- ChromaDB / FAISS
- PostgreSQL
- GitHub Actions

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

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

Then open the Streamlit app:

```bash
streamlit run frontend/streamlit_app.py
```

## API

- `GET /health`
- `POST /run-pipeline`

## Notes

The code is designed as an extensible starter. It can be upgraded with real LLM tool-calling, vector search, PostgreSQL storage, and a more advanced LangGraph graph definition as your system grows.
