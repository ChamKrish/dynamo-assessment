import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def test_findings_saved():
    """Verifies the 'Save your findings so they can be reviewed' criterion."""
    assert REPORT_PATH.exists(), "The findings report was not saved to /app/report.json"

def test_total_requests():
    """Verifies the 'how many requests there were' criterion."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == 6, "Incorrect total request count"

def test_unique_clients():
    """Verifies the 'the clients involved' criterion."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == 3, "Incorrect unique clients count"

def test_popular_pages():
    """Verifies the 'which pages were popular' criterion."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == "/index.html", "Incorrect top popular page"
