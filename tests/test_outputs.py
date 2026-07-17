import json
from pathlib import Path


OUTPUT_FILE = Path("/app/report.json")

REQUIRED_FIELDS = {
    "total_requests",
    "unique_client_ips",
    "requests_by_path",
    "most_requested_path",
}

EXPECTED_CLIENTS = [
    "10.0.0.5",
    "192.168.0.1",
    "192.168.0.2",
]

EXPECTED_PATH_COUNTS = {
    "/about.html": 2,
    "/api/login": 1,
    "/index.html": 3,
}


def read_report():
    assert OUTPUT_FILE.exists(), "Missing required artifact: /app/report.json"

    try:
        return json.loads(OUTPUT_FILE.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(
            f"/app/report.json must contain valid JSON: {exc}"
        ) from exc


def test_criterion_1_exact_report_schema():
    """Instruction criterion 1: the artifact is a JSON object with exactly the four required fields."""
    report = read_report()

    assert isinstance(report, dict), "The report must be a JSON object"
    assert set(report.keys()) == REQUIRED_FIELDS


def test_criterion_2_non_empty_request_total():
    """Instruction criterion 2: total_requests is the integer number of non-empty log records."""
    report = read_report()

    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6


def test_criterion_3_sorted_distinct_clients():
    """Instruction criterion 3: unique_client_ips lists each client once in lexicographic order."""
    report = read_report()

    assert report["unique_client_ips"] == EXPECTED_CLIENTS


def test_criterion_4_complete_path_frequencies():
    """Instruction criterion 4: requests_by_path contains every path and its full integer frequency."""
    report = read_report()

    assert report["requests_by_path"] == EXPECTED_PATH_COUNTS
    assert all(
        type(count) is int
        for count in report["requests_by_path"].values()
    )


def test_criterion_5_top_path_with_tie_break():
    """Instruction criterion 5: most_requested_path uses count first and lexicographic order for ties."""
    report = read_report()

    assert report["most_requested_path"] == "/index.html"
