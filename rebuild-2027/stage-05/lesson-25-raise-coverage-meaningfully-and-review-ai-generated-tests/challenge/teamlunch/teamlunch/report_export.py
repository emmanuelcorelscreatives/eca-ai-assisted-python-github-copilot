"""TeamLunch report exporter."""

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from teamlunch.legacy_reports import format_report
from teamlunch.reporting_core import ReportRow, calculate_report


@dataclass(frozen=True)
class ExportReceipt:
    path: Path
    generated_at: datetime
    order_count: int
    total_cents: int

    def as_tuple(self) -> tuple[str, str, int, int]:
        generated_iso = self.generated_at.isoformat(timespec="seconds").replace("+00:00", "Z")
        return (
            str(self.path),
            generated_iso,
            self.order_count,
            self.total_cents,
        )


def build_export_filename(prefix: str | None = None) -> str:
    """Build a UTC timestamped report filename."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    label = (prefix or "teamlunch_report").strip()
    return f"{label}_{stamp}.txt"


def export_text_report_receipt(
    rows: Sequence[ReportRow],
    output_dir: str,
    filename: str | None = None,
) -> ExportReceipt:
    """Write a formatted text report to disk and return its receipt."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    name = filename if filename else build_export_filename()
    full_path = output_path / name
    total_cents, order_count, _, _ = calculate_report(rows)
    generated_at = datetime.now(timezone.utc)
    generated_iso = generated_at.isoformat(timespec="seconds").replace("+00:00", "Z")
    body = f"Generated: {generated_iso}\n" + format_report(rows) + "\n"
    full_path.write_text(body, encoding="utf-8")
    return ExportReceipt(
        path=full_path,
        generated_at=generated_at,
        order_count=order_count,
        total_cents=total_cents,
    )


def export_text_report(
    rows: Sequence[ReportRow],
    output_dir: str,
    filename: str | None = None,
) -> tuple[str, str, int, int]:
    """Write a report and return the legacy tuple result."""
    return export_text_report_receipt(rows, output_dir, filename).as_tuple()
