"""Entry emitter for the make.fun "Call the Bitcoin number" competition.

Reads the single-line price call from ``line.txt`` alongside this script and
writes an exact, deterministic, world-readable copy to ``entry.txt`` inside
``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``).
"""

import os
from pathlib import Path


def _resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Treat an empty env var the same as unset so graders get a valid path.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the entry line deterministically into the target output directory."""
    # Resolve relative to this script so invocation from any working directory works.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = _resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Force 0644 permissions regardless of process umask so entry.txt is world-readable.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
