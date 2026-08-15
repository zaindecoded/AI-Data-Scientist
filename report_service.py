from __future__ import annotations

from typing import Any, Dict


class ReportService:
    def __init__(self):
        self.reports = []

    def generate_report(self, title: str, summary: str) -> Dict[str, Any]:
        report = {"title": title, "summary": summary}
        self.reports.append(report)
        return report

    def list_reports(self) -> list[Dict[str, Any]]:
        return self.reports
