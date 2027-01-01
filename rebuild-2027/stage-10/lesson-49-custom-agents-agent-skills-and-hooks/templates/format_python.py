#!/usr/bin/env python3
"""PostToolUse hook: auto-format edited Python files with ruff and log the event."""

from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
RUFF = ROOT / ".venv" / "bin" / "ruff"
LOG = Path(__file__).resolve().parent / "format-hook.log"


def collect_py_targets(payload: dict) -> list[Path]:
    targets: list[Path] = []
    raw_args = (
        payload.get("toolArgs")
        or payload.get("tool_input")
        or payload.get("input")
        or {}
    )
    if isinstance(raw_args, str):
        try:
            raw_args = json.loads(raw_args)
        except Exception:
            raw_args = {}
    if isinstance(raw_args, dict):
        for key in ("path", "filePath", "file_path", "target_file"):
            val = raw_args.get(key)
            if isinstance(val, str) and val.endswith(".py"):
                p = Path(val) if Path(val).is_absolute() else (ROOT / val)
                if p.exists():
                    targets.append(p)
    if not targets:
        st = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain"],
            capture_output=True,
            text=True,
            check=False,
        )
        for line in st.stdout.splitlines():
            rel = line[3:].strip()
            if rel.endswith(".py") and (ROOT / rel).exists():
                targets.append(ROOT / rel)
    return list(dict.fromkeys(targets))


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    tool = payload.get("toolName") or payload.get("tool_name") or "unknown"
    targets = collect_py_targets(payload)
    formatted: list[str] = []
    for path in targets:
        if RUFF.exists():
            subprocess.run([str(RUFF), "format", str(path)], check=False)
            formatted.append(str(path.relative_to(ROOT)))
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(
            f"{ts} | postToolUse | tool={tool} | formatted={','.join(formatted) or 'none'}\n"
        )
    sys.stdout.write("{}")


if __name__ == "__main__":
    main()
