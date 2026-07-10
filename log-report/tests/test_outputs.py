import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists_and_valid():
    """1. Save the findings to /app/report.json as a valid JSON file."""
    assert REPORT_PATH.exists(), f"File {REPORT_PATH} does not exist"
    try:
        with open(REPORT_PATH) as f:
            json.load(f)
    except json.JSONDecodeError:
        assert False, f"File {REPORT_PATH} is not a valid JSON file"


def test_total_requests():
    """2. The JSON report contains the correct total number of requests under the key "total_requests"."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "total_requests" in data, "Key 'total_requests' not found in report"
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"


def test_unique_ips():
    """3. The JSON report contains the correct number of unique client IP addresses under the key "unique_ips"."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "unique_ips" in data, "Key 'unique_ips' not found in report"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"


def test_top_path():
    """4. The JSON report contains the correct most popular request path under the key "top_path"."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "top_path" in data, "Key 'top_path' not found in report"
    assert data["top_path"] == "/index.html", f"Expected top path '/index.html', got '{data['top_path']}'"
