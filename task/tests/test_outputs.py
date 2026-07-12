import json
from pathlib import Path


def test_report_exists_and_valid():
    """The agent produced a valid JSON report file at /app/report.json."""
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found at /app/report.json"
    with open(path) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json is not a JSON object"


def test_total_requests():
    """The report correctly counts the total number of requests."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected total_requests to be 6, got {data.get('total_requests')}"


def test_unique_ips():
    """The report correctly counts the number of unique IP addresses."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"Expected unique_ips to be 3, got {data.get('unique_ips')}"


def test_top_path():
    """The report correctly identifies the most requested path."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"Expected top_path to be '/index.html', got {data.get('top_path')}"
