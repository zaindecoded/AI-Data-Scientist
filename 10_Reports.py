import streamlit as st
import pandas as pd
from datetime import datetime
import io
import sys
from pathlib import Path

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from components.theme import apply_theme, page_header


def _pdf_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


REPORT_CONTENT = {
    "Data Quality Report": {
        "summary": "The dataset is suitable for analysis after targeted remediation of missing and duplicate values.",
        "metrics": [("Records", "1,248"), ("Completeness", "94.5%"), ("Duplicates", "2.1%")],
        "findings": ["Three columns contain missing values above the review threshold.", "Duplicate records are concentrated in historical imports.", "Schema and data types are consistent across all supplied files."],
        "recommendations": ["Impute missing numeric values using a documented rule.", "Deduplicate records using the business key before training.", "Add a freshness check to the ingestion workflow."],
        "chart_title": "Completeness by critical field",
        "chart": [("Customer", 98), ("Date", 100), ("Revenue", 96), ("Region", 93), ("Segment", 86)],
    },
    "EDA Summary": {
        "summary": "Exploratory analysis shows a healthy mix of numeric and categorical features with several actionable patterns.",
        "metrics": [("Features", "25"), ("Numeric", "18"), ("Categories", "7")],
        "findings": ["Revenue is right-skewed, with a small high-value customer segment.", "Region and segment explain the largest variation in outcomes.", "Two features show strong correlation and should be monitored for redundancy."],
        "recommendations": ["Apply a log transform to highly skewed monetary fields.", "Create segment-level views for the long-tail customers.", "Review correlated variables before model training."],
        "chart_title": "Relative feature variation",
        "chart": [("Revenue", 92), ("Orders", 74), ("Tenure", 61), ("Region", 52), ("Segment", 47)],
    },
    "Model Performance Report": {
        "summary": "The selected Random Forest model meets the current validation target and generalizes consistently across folds.",
        "metrics": [("Accuracy", "94.5%"), ("F1 Score", "0.92"), ("ROC-AUC", "0.96")],
        "findings": ["Random Forest outperforms the baseline by 8.3 percentage points.", "Precision is strongest for the high-volume customer segment.", "Recall declines modestly for the least represented class."],
        "recommendations": ["Validate thresholds against the cost of false negatives.", "Collect additional examples for the underrepresented class.", "Track performance drift after deployment."],
        "chart_title": "Candidate model validation score",
        "chart": [("Baseline", 71), ("Logistic", 84), ("XGBoost", 91), ("Random Forest", 95), ("SVM", 88)],
    },
    "Feature Importance Report": {
        "summary": "Model decisions are dominated by customer value and engagement signals, with a clear drop after the top features.",
        "metrics": [("Top Feature", "Revenue"), ("Top 3 Impact", "68%"), ("Stable Features", "11")],
        "findings": ["Revenue contributes more than one-third of the overall model signal.", "Engagement and tenure provide complementary predictive value.", "Low-impact features can be reviewed for removal or consolidation."],
        "recommendations": ["Prioritize monitoring for the top three features.", "Validate business ownership of high-impact fields.", "Retire features that remain consistently low-impact."],
        "chart_title": "Normalized feature importance",
        "chart": [("Revenue", 35), ("Engagement", 20), ("Tenure", 13), ("Orders", 10), ("Region", 7)],
    },
    "Executive Summary": {
        "summary": "The pipeline is delivering reliable data, strong model performance, and a focused set of business actions.",
        "metrics": [("Quality Score", "94.5%"), ("Best Accuracy", "94.5%"), ("Actions", "3")],
        "findings": ["Data is ready for scheduled model refreshes after minor cleanup.", "The selected model exceeds the expected validation target.", "Customer value and engagement are the primary levers for action."],
        "recommendations": ["Approve a monitored pilot deployment.", "Assign owners for data quality and drift alerts.", "Review results with stakeholders each reporting cycle."],
        "chart_title": "Business readiness indicators",
        "chart": [("Data", 95), ("Model", 95), ("Explainability", 88), ("Monitoring", 72), ("Readiness", 86)],
    },
    "Full Pipeline Report": {
        "summary": "The end-to-end pipeline completed successfully, from validation through model selection and explainability.",
        "metrics": [("Pipeline Steps", "6"), ("Duration", "42 sec"), ("Best Score", "94.5%")],
        "findings": ["Validation and feature engineering completed without blocking errors.", "The model selection stage identified a stable leading candidate.", "Explainability results align with the observed exploratory patterns."],
        "recommendations": ["Schedule the pipeline with source freshness checks.", "Register the approved model and retain its validation artifacts.", "Configure alerts for quality, latency, and model drift."],
        "chart_title": "Pipeline stage completion",
        "chart": [("Validate", 100), ("EDA", 100), ("Features", 100), ("Train", 100), ("Explain", 100)],
    },
}


def build_pdf_report(
    report_type: str,
    generated_at: datetime,
    include_data_profile: bool,
    include_visualizations: bool,
    include_recommendations: bool,
) -> bytes:
    """Create a report-specific PDF without relying on an external PDF engine."""
    report = REPORT_CONTENT[report_type]
    content = []

    def add_text(x: int, y: int, font: str, size: int, text: str, color: str = "0 0 0") -> None:
        content.extend([color + " rg", "BT", f"/{font} {size} Tf", f"1 0 0 1 {x} {y} Tm ({_pdf_escape(text)}) Tj", "ET"])

    add_text(50, 748, "F2", 22, report_type, "0.12 0.35 0.55")
    add_text(50, 728, "F1", 9, f"Generated {generated_at.strftime('%Y-%m-%d %H:%M')} | AI Data Scientist")
    add_text(50, 692, "F2", 13, "Executive Summary", "0.12 0.35 0.55")
    add_text(50, 674, "F1", 10, report["summary"])
    if include_data_profile:
        add_text(50, 656, "F1", 9, "Data profile: 1,248 records, 25 features, latest refresh completed successfully.", "0.25 0.25 0.25")

    for index, (label, value) in enumerate(report["metrics"]):
        x_position = 50 + index * 170
        content.extend(["0.91 0.96 0.98 rg", f"{x_position} 592 150 46 re f", "0.12 0.35 0.55 RG", f"{x_position} 592 150 46 re S"])
        add_text(x_position + 10, 620, "F1", 8, label, "0.25 0.25 0.25")
        add_text(x_position + 10, 602, "F2", 16, value, "0.12 0.35 0.55")

    add_text(50, 562, "F2", 13, "Key Findings", "0.12 0.35 0.55")
    for index, finding in enumerate(report["findings"]):
        add_text(60, 542 - index * 17, "F1", 9, f"{index + 1}. {finding}")

    next_section_y = 476
    if include_recommendations:
        add_text(50, next_section_y, "F2", 13, "Recommended Actions", "0.12 0.35 0.55")
        for index, recommendation in enumerate(report["recommendations"]):
            add_text(60, next_section_y - 20 - index * 17, "F1", 9, f"{index + 1}. {recommendation}")
        next_section_y -= 82

    if include_visualizations:
        chart_bottom = 155
        chart_height = 150
        chart_left = 65
        chart_width = 470
        add_text(50, chart_bottom + chart_height + 25, "F2", 13, report["chart_title"], "0.12 0.35 0.55")
        content.extend(["0.55 0.55 0.55 RG", f"{chart_left} {chart_bottom} m {chart_left} {chart_bottom + chart_height} l S", f"{chart_left} {chart_bottom} m {chart_left + chart_width} {chart_bottom} l S"])
        bar_width = 54
        for index, (label, value) in enumerate(report["chart"]):
            x_position = chart_left + 28 + index * 88
            bar_height = int(chart_height * value / 100)
            content.extend(["0.12 0.47 0.71 rg", f"{x_position} {chart_bottom} {bar_width} {bar_height} re f"])
            add_text(x_position, chart_bottom + bar_height + 6, "F2", 8, f"{value}%", "0.12 0.35 0.55")
            add_text(x_position, chart_bottom - 16, "F1", 7, label, "0.25 0.25 0.25")

    add_text(50, 60, "F1", 8, "Confidential internal report | Generated by AI Data Scientist", "0.35 0.35 0.35")
    stream = "\n".join(content).encode("latin-1")
    stream = "\n".join(content).encode("latin-1")

    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>",
        b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream",
    ]

    pdf = io.BytesIO()
    pdf.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for object_number, object_data in enumerate(objects, start=1):
        offsets.append(pdf.tell())
        pdf.write(f"{object_number} 0 obj\n".encode("ascii"))
        pdf.write(object_data)
        pdf.write(b"\nendobj\n")
    xref_offset = pdf.tell()
    pdf.write(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    pdf.write(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        pdf.write(f"{offset:010d} 00000 n \n".encode("ascii"))
    pdf.write(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF\n".encode("ascii")
    )
    return pdf.getvalue()

st.set_page_config(page_title="Reports", layout="wide")
apply_theme()
page_header(
    "Reporting workspace",
    "Decision-ready reports",
    "Configure an analysis brief, review its narrative, and export a shareable report.",
)

st.markdown('<div class="section-label">Recent exports</div>', unsafe_allow_html=True)

# Sample reports
reports = {
    'Report Name': [
        'Data Quality Report - 2024-08-15',
        'EDA Summary - Initial Analysis',
        'Model Performance Report',
        'Feature Importance Analysis'
    ],
    'Type': ['Data Quality', 'EDA', 'Model Metrics', 'Feature Analysis'],
    'Generated': [
        datetime.now() - pd.Timedelta(hours=2),
        datetime.now() - pd.Timedelta(hours=1),
        datetime.now() - pd.Timedelta(minutes=30),
        datetime.now() - pd.Timedelta(minutes=5)
    ],
    'Status': ['✅ Complete', '✅ Complete', '🔄 In Progress', '✅ Complete'],
    'File Format': ['PDF', 'HTML', 'PDF', 'HTML']
}

df_reports = pd.DataFrame(reports)
df_reports['Generated'] = df_reports['Generated'].dt.strftime('%Y-%m-%d %H:%M')

overview_columns = st.columns(3)
overview_columns[0].metric("Reports this week", "12", "+3 from last week")
overview_columns[1].metric("Average quality score", "94.5%", "+1.2 pts")
overview_columns[2].metric("Scheduled exports", "3", "Next: Monday 09:00")
st.dataframe(df_reports, use_container_width=True)

st.markdown('<div class="section-label">Build a report</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    report_type = st.selectbox(
        "Report Type",
        [
            "Data Quality Report",
            "EDA Summary",
            "Model Performance Report",
            "Feature Importance Report",
            "Executive Summary",
            "Full Pipeline Report"
        ]
    )

with col2:
    export_format = st.selectbox("Export Format", ["PDF", "HTML", "CSV"])

selected_report = REPORT_CONTENT[report_type]
metric_columns = st.columns(3)
for column, (label, value) in zip(metric_columns, selected_report["metrics"]):
    column.metric(label, value)

preview_column, chart_column = st.columns([1.25, 1])
with preview_column:
    st.caption("REPORT BRIEF")
    st.write(selected_report["summary"])
    st.caption("KEY QUESTION")
    st.write(selected_report["findings"][0])
with chart_column:
    chart_data = pd.DataFrame(selected_report["chart"], columns=["Metric", "Score"]).set_index("Metric")
    st.bar_chart(chart_data, color="#087e8b", height=180)

st.markdown('<div class="section-label">Include in export</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    include_data_profile = st.checkbox("Include Data Profile", value=True)

with col2:
    include_visualizations = st.checkbox("Include Visualizations", value=True)

with col3:
    include_recommendations = st.checkbox("Include Recommendations", value=True)

if st.button("Generate report", use_container_width=True):
    with st.spinner(f"Generating {report_type}..."):
        import time
        time.sleep(1)  # Simulate generation time
        
        if export_format == "PDF":
            try:
                generated_at = datetime.now()
                pdf_data = build_pdf_report(
                    report_type,
                    generated_at,
                    include_data_profile,
                    include_visualizations,
                    include_recommendations,
                )
                
                st.success(f"✓ PDF Report generated: {report_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf")
                st.download_button(
                    label=f"📥 Download {report_type} (PDF)",
                    data=pdf_data,
                    file_name=f"{report_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf",
                    mime="application/pdf"
                )
            except Exception as e:
                st.error(f"Error generating PDF: {str(e)}")
        
        elif export_format == "HTML":
            metric_html = "".join(
                f'<div class="metric">{label}: <b>{value}</b></div>'
                for label, value in selected_report["metrics"]
            )
            findings_html = "".join(f"<li>{finding}</li>" for finding in selected_report["findings"])
            recommendations_html = "".join(
                f"<li>{recommendation}</li>" for recommendation in selected_report["recommendations"]
            )
            html_content = f"""
            <html>
            <head>
                <title>{report_type}</title>
                <style>
                    body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 40px; background-color: #f5f5f5; }}
                    .container {{ background-color: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
                    h1 {{ color: #1f77b4; border-bottom: 3px solid #1f77b4; padding-bottom: 10px; }}
                    h2 {{ color: #333; margin-top: 20px; }}
                    .metric {{ background-color: #f9f9f9; padding: 10px; margin: 10px 0; border-left: 4px solid #1f77b4; }}
                    footer {{ margin-top: 30px; border-top: 1px solid #ddd; padding-top: 10px; color: #666; font-size: 12px; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>{report_type}</h1>
                    <p><b>Generated on:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                    
                    <h2>Executive Summary</h2>
                    <p>{selected_report['summary']}</p>
                    
                    <h2>Metrics</h2>
                    {metric_html}
                    
                    <h2>Key Findings</h2>
                    <ol>{findings_html}</ol>
                    <h2>Recommendations</h2>
                    <ol>
                        {recommendations_html}
                    </ol>
                    
                    <footer>Report generated by AI Data Scientist on {datetime.now().strftime('%Y-%m-%d')}</footer>
                </div>
            </body>
            </html>
            """
            st.success(f"✓ HTML Report generated: {report_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html")
            st.download_button(
                label=f"📥 Download {report_type} (HTML)",
                data=html_content,
                file_name=f"{report_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.html",
                mime="text/html"
            )
        
        else:  # CSV
            csv_rows = [
                ("Generated", datetime.now().strftime('%Y-%m-%d %H:%M:%S')),
                ("Report Type", report_type),
                *selected_report["metrics"],
                ("Status", "Complete"),
            ]
            csv_content = "Report Name,Value\n" + "\n".join(f"{name},{value}" for name, value in csv_rows)
            st.success(f"✓ CSV Report generated: {report_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
            st.download_button(
                label=f"📥 Download {report_type} (CSV)",
                data=csv_content,
                file_name=f"{report_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

st.markdown('<div class="section-label">Current report preview</div>', unsafe_allow_html=True)
tab_summary, tab_findings, tab_actions = st.tabs(["Summary", "Findings", "Actions"])
with tab_summary:
    st.write(selected_report["summary"])
    st.caption("The selected metrics and chart above are included in PDF reports when their respective options are enabled.")
with tab_findings:
    for finding in selected_report["findings"]:
        st.write(f"- {finding}")
with tab_actions:
    for index, recommendation in enumerate(selected_report["recommendations"], start=1):
        st.write(f"{index}. {recommendation}")
