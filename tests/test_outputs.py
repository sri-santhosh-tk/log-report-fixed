import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    return json.loads(REPORT_PATH.read_text())


def _expected():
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


def test_criterion_1_valid_json_with_required_keys():
    """Criterion 1: report.json exists, is valid JSON, and has exactly the
    keys total_requests, unique_ips, top_path."""
    report = _load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected keys: {sorted(report.keys())}"
    )


def test_criterion_2_total_requests_correct():
    """Criterion 2: total_requests matches the true line count in access.log."""
    report = _load_report()
    expected = _expected()
    assert report["total_requests"] == expected["total_requests"], (
        f"got {report['total_requests']}, expected {expected['total_requests']}"
    )


def test_criterion_3_unique_ips_correct():
    """Criterion 3: unique_ips matches the true distinct IP count."""
    report = _load_report()
    expected = _expected()
    assert report["unique_ips"] == expected["unique_ips"], (
        f"got {report['unique_ips']}, expected {expected['unique_ips']}"
    )


def test_criterion_4_top_path_correct():
    """Criterion 4: top_path matches the most frequently requested path."""
    report = _load_report()
    expected = _expected()
    assert report["top_path"] == expected["top_path"], (
        f"got {report['top_path']!r}, expected {expected['top_path']!r}"
    )