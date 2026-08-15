import streamlit as st


def apply_theme() -> None:
    st.markdown(
        """
        <style>
        :root {
            --canvas: #f6f8fb;
            --ink: #172033;
            --muted: #667085;
            --line: #d9e1eb;
            --teal: #087e8b;
            --navy: #183153;
            --amber: #b54708;
        }
        .stApp { background: var(--canvas); color: var(--ink); }
        .block-container { max-width: 1440px; padding: 2rem 2.5rem 3rem; }
        [data-testid="stSidebar"] { background: var(--navy); }
        [data-testid="stSidebar"] * { color: #f7fbff; }
        [data-testid="stSidebar"] [data-testid="stMarkdown"] p { color: #cbd8e8; font-size: 0.88rem; }
        h1, h2, h3 { color: var(--ink); letter-spacing: 0 !important; }
        h1 { font-weight: 700; }
        [data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 6px;
            padding: 1rem 1.1rem;
        }
        [data-testid="stMetricLabel"] { color: var(--muted); }
        [data-testid="stMetricValue"] { color: var(--navy); }
        [data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 6px; overflow: hidden; }
        .stButton > button, .stDownloadButton > button {
            background: var(--teal); border: 1px solid var(--teal); color: #ffffff;
            border-radius: 5px; font-weight: 600; min-height: 2.55rem;
        }
        .stButton > button:hover, .stDownloadButton > button:hover { background: #066673; border-color: #066673; color: #ffffff; }
        [data-testid="stForm"] { background: #ffffff; border: 1px solid var(--line); border-radius: 6px; padding: 1.35rem; }
        .eyebrow { color: var(--teal); font-size: 0.78rem; font-weight: 700; letter-spacing: 0 !important; text-transform: uppercase; }
        .page-title { color: var(--navy); font-size: 2rem; font-weight: 700; line-height: 1.15; margin: 0.15rem 0 0.35rem; }
        .page-subtitle { color: var(--muted); font-size: 1rem; margin: 0; }
        .section-label { color: var(--navy); font-size: 1rem; font-weight: 700; margin: 1.8rem 0 0.7rem; }
        .report-status { color: var(--muted); font-size: 0.86rem; }
        .status-strip { background: #e8f5ef; border: 1px solid #b9dfcd; border-radius: 6px; color: #14532d; padding: 0.8rem 1rem; font-weight: 600; }
        .status-strip.warn { background: #fff7e8; border-color: #f2d39a; color: #92400e; }
        .workflow-item { background: #ffffff; border: 1px solid var(--line); border-radius: 6px; min-height: 104px; padding: 1rem; }
        .workflow-item .step { color: var(--teal); font-size: 0.75rem; font-weight: 700; letter-spacing: 0 !important; text-transform: uppercase; }
        .workflow-item .name { color: var(--navy); font-size: 1rem; font-weight: 700; margin: 0.45rem 0 0.25rem; }
        .workflow-item .detail { color: var(--muted); font-size: 0.84rem; }
        .activity-item { border-left: 3px solid var(--teal); padding: 0.2rem 0 0.2rem 0.8rem; margin: 0.75rem 0; }
        .activity-item strong { color: var(--navy); display: block; }
        .activity-item span { color: var(--muted); font-size: 0.85rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(eyebrow: str, title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="eyebrow">{eyebrow}</div><div class="page-title">{title}</div><p class="page-subtitle">{subtitle}</p>',
        unsafe_allow_html=True,
    )
