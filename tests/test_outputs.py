'''
from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


'''


import json
import re
from collections import Counter
from pathlib import Path
 
REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
 
 
def _compute_expected():
    """Independently re-derive the correct answer from the log itself
    (does not reuse solve.py) so the test proves correctness, not just
    that a file was produced."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }
 
 
def test_report_exists():
    """Verifies instruction.md step 5: a report file must exist at
    /app/report.json."""
    assert REPORT_PATH.exists(), "no report.json found"
 
 
def test_report_is_valid_json():
    """Verifies instruction.md step 5: the report must be valid JSON."""
    json.loads(REPORT_PATH.read_text())
 
 
def test_report_has_required_fields():
    """Verifies instruction.md step 5: the report must contain exactly
    the three named fields (total_requests, unique_ips, top_path)."""
    data = json.loads(REPORT_PATH.read_text())
    for field in ("total_requests", "unique_ips", "top_path"):
        assert field in data, f"missing required field: {field}"
 
 
def test_total_requests_correct():
    """Verifies instruction.md step 2: total_requests must equal the
    real number of log lines."""
    expected = _compute_expected()
    data = json.loads(REPORT_PATH.read_text())
    assert data["total_requests"] == expected["total_requests"], (
        f"total_requests wrong: got {data['total_requests']}, "
        f"expected {expected['total_requests']}"
    )
 
 
def test_unique_ips_correct():
    """Verifies instruction.md step 3: unique_ips must equal the real
    number of distinct client IPs."""
    expected = _compute_expected()
    data = json.loads(REPORT_PATH.read_text())
    assert data["unique_ips"] == expected["unique_ips"], (
        f"unique_ips wrong: got {data['unique_ips']}, "
        f"expected {expected['unique_ips']}"
    )
 
 
def test_top_path_correct():
    """Verifies instruction.md step 4: top_path must equal the real
    most-requested path."""
    expected = _compute_expected()
    data = json.loads(REPORT_PATH.read_text())
    assert data["top_path"] == expected["top_path"], (
        f"top_path wrong: got {data['top_path']}, "
        f"expected {expected['top_path']}"
    )