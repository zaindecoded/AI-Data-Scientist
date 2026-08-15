from __future__ import annotations

from hashlib import sha256
from typing import Any, Tuple

import pandas as pd
import streamlit as st


def initialize_dataset_state() -> None:
    defaults = {
        "uploaded_data": None,
        "engineered_data": None,
        "dataset_info": None,
        "dataset_revision": 0,
        "dataset_fingerprint": None,
        "engineering_history": [],
        "training_result": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def set_uploaded_dataset(df: pd.DataFrame, name: str, file_bytes: bytes) -> Tuple[bool, int]:
    """Activate a newly uploaded dataset and invalidate all derived state."""
    initialize_dataset_state()
    fingerprint = sha256(file_bytes).hexdigest()
    if fingerprint == st.session_state.dataset_fingerprint:
        return False, st.session_state.dataset_revision

    revision = st.session_state.dataset_revision + 1
    st.session_state.uploaded_data = df.copy()
    st.session_state.engineered_data = None
    st.session_state.dataset_revision = revision
    st.session_state.dataset_fingerprint = fingerprint
    st.session_state.dataset_info = {
        "name": name,
        "rows": len(df),
        "columns": len(df.columns),
        "size": int(df.memory_usage(deep=True).sum()),
        "revision": revision,
    }
    st.session_state.engineering_history = []
    st.session_state.training_result = None
    return True, revision


def get_active_dataset() -> Tuple[pd.DataFrame | None, str]:
    initialize_dataset_state()
    engineered = st.session_state.engineered_data
    if engineered is not None:
        return engineered.copy(), "engineered dataset"
    uploaded = st.session_state.uploaded_data
    if uploaded is not None:
        return uploaded.copy(), "uploaded dataset"
    return None, "no dataset"


def save_engineered_dataset(df: pd.DataFrame, operation: str) -> None:
    initialize_dataset_state()
    st.session_state.engineered_data = df.copy()
    st.session_state.engineering_history.append(operation)


def dataset_summary() -> dict[str, Any] | None:
    initialize_dataset_state()
    return st.session_state.dataset_info
