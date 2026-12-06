"""Regenerate the browser app's bundled data files.

    python web/build_data.py

- web/samples_data.js  <- results/measurement.json (the Python-side
  measured results, shown in the app as 「実測済みサンプル」)
- web/fixtures_data.js <- tests/fixtures/*.html plus the same stub
  well-known files the Python tests use (tests/test_checks.py), so the
  in-app fixture self-diagnosis scores exactly what the Python tests
  score.

Both outputs are generated files; do not edit them by hand.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from test_checks import GOOD_LLMS, GOOD_ROBOTS  # noqa: E402

# Mirrors the bad-fixture stub in tests/test_checks.py (TestBadFixture).
BAD_ROBOTS = ("User-agent: GPTBot\nDisallow: /\n\n"
              "User-agent: ClaudeBot\nDisallow: /\n\n"
              "User-agent: *\nAllow: /\n")


def build_samples() -> None:
    data = json.loads((ROOT / "results" / "measurement.json")
                      .read_text(encoding="utf-8"))
    out = (
        "/* Generated from results/measurement.json by the Python measurement run.\n"
        " * Do not edit by hand. Regenerate: python -m agent_ready_lab batch,\n"
        " * then python web/build_data.py (see README: web/samples_data.js). */\n"
        "window.MEASUREMENT_DATA = "
        + json.dumps(data, ensure_ascii=False) + ";\n"
    )
    (WEB / "samples_data.js").write_text(out, encoding="utf-8")
    print(f"wrote web/samples_data.js ({len(data)} entries)")


def build_fixtures() -> None:
    good_html = (ROOT / "tests" / "fixtures" / "good.html").read_text(encoding="utf-8")
    bad_html = (ROOT / "tests" / "fixtures" / "bad.html").read_text(encoding="utf-8")
    fixtures = {
        "good": {
            "html": good_html,
            "robotsStatus": 200,
            "robotsText": GOOD_ROBOTS,
            "llmsStatus": 200,
            "llmsText": GOOD_LLMS,
            "sitemap": "found",
            "declaredCharset": "utf-8",
            "expected": {"min": 85,
                         "note": "良い例: スコア 85 以上が期待値（Python 側テストと同一）"},
        },
        "bad": {
            "html": bad_html,
            "robotsStatus": 200,
            "robotsText": BAD_ROBOTS,
            "llmsStatus": 404,
            "llmsText": "",
            "sitemap": "absent",
            "declaredCharset": "shift_jis",
            "expected": {"max": 50,
                         "note": "悪い例: スコア 50 以下が期待値（Python 側テストと同一）"},
        },
    }
    out = (
        "/* Generated from tests/fixtures/*.html and the stub well-known files used by\n"
        " * tests/test_checks.py. Do not edit by hand. Regenerate: python web/build_data.py. */\n"
        "window.FIXTURES = "
        + json.dumps(fixtures, ensure_ascii=False) + ";\n"
    )
    (WEB / "fixtures_data.js").write_text(out, encoding="utf-8")
    print("wrote web/fixtures_data.js")


if __name__ == "__main__":
    build_samples()
    build_fixtures()
