"""Legacy TeamLunch report exporter (Python 3.8 style — ready for Lesson 19 modernization)."""

from datetime import datetime
import os
import os.path
from typing import Dict, List, Optional, Tuple

from teamlunch.legacy_reports import format_report
from teamlunch.reporting_core import calculate_report


def build_export_filename(prefix: Optional[str] = None) -> str:
    """Build a UTC timestamped report filename using legacy datetime.utcnow()."""
    stamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    label = (prefix or "teamlunch_report").strip()
    return f"{label}_{stamp}.txt"


def export_text_report(
    rows: List[Dict],
    output_dir: str,
    filename: Optional[str] = None,
) -> Tuple[str, str, int, int]:
    """Write a formatted text report to disk and return (path, timestamp_iso, order_count, total_cents)."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    name = filename if filename else build_export_filename()
    full_path = os.path.join(output_dir, name)
    total_cents, order_count, _, _ = calculate_report(rows)
    generated_iso = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    body = f"Generated: {generated_iso}\n" + format_report(rows) + "\n"
    with open(full_path, "w", encoding="utf-8") as fh:
        fh.write(body)
    return (full_path, generated_iso, order_count, total_cents)
