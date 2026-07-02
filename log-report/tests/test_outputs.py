import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_exists_and_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    _load()  # raises json.JSONDecodeError if not valid JSON


def test_total_requests():
    """Success criterion 2: total_requests equals the correct integer count of log lines."""
    data = _load()
    assert "total_requests" in data, "key 'total_requests' missing from report.json"
    assert data["total_requests"] == 6, (
        f"expected total_requests=6, got {data['total_requests']}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the correct integer count of distinct client IPs."""
    data = _load()
    assert "unique_ips" in data, "key 'unique_ips' missing from report.json"
    assert data["unique_ips"] == 3, (
        f"expected unique_ips=3, got {data['unique_ips']}"
    )


def test_top_path():
    """Success criterion 4: top_path equals the correct most-requested URL path."""
    data = _load()
    assert "top_path" in data, "key 'top_path' missing from report.json"
    assert data["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {data['top_path']}"
    )
