"""Tests for teamlunch.report_export (pinning behavior across Lesson 19 modernization)."""

from pathlib import Path
from teamlunch.report_export import build_export_filename, export_text_report


def test_build_export_filename_default_and_custom_prefix():
    default_name = build_export_filename()
    assert default_name.startswith("teamlunch_report_")
    assert default_name.endswith(".txt")
    custom = build_export_filename("weekly")
    assert custom.startswith("weekly_")
    assert custom.endswith(".txt")


def test_export_text_report_writes_file_and_returns_metadata(tmp_path):
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(2, 1500)], "n": 1},
        {"d": "Tue", "p": "Ben", "it": [(1, 1000)], "n": 1},
    ]
    out_dir = tmp_path / "exports"
    result = export_text_report(rows, str(out_dir), filename="summary.txt")
    full_path, generated_iso, order_count, total_cents = result
    written = Path(full_path)
    assert written.exists()
    assert written.name == "summary.txt"
    assert generated_iso.endswith("Z")
    assert order_count == 2
    assert total_cents == 4000
    text = written.read_text(encoding="utf-8")
    assert "Generated: " in text
    assert "Orders: 2" in text
    assert "Total: $40.00" in text


def test_export_text_report_handles_empty_rows(tmp_path):
    full_path, generated_iso, order_count, total_cents = export_text_report(
        [], str(tmp_path), filename="empty.txt"
    )
    assert order_count == 0
    assert total_cents == 0
    assert generated_iso.endswith("Z")
    assert "No orders." in Path(full_path).read_text(encoding="utf-8")
