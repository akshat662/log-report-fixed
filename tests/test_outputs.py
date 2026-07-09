import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json was not created"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion: report.json contains the correct total_requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion: report.json contains the correct unique_ips."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion: report.json contains the correct top_path."""
    report = load_report()
    assert report["top_path"] == "/index.html"
