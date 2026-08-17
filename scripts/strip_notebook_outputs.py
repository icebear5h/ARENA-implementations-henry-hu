#!/usr/bin/env python3
"""Remove generated execution state from notebooks while preserving source cells."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def strip_notebook(path: Path) -> tuple[int, int]:
    notebook = json.loads(path.read_text())
    removed_outputs = 0
    cleared_execution_counts = 0

    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "code":
            continue

        removed_outputs += len(cell.get("outputs", []))
        cell["outputs"] = []

        if cell.get("execution_count") is not None:
            cleared_execution_counts += 1
        cell["execution_count"] = None

        metadata = cell.get("metadata", {})
        metadata.pop("execution", None)
        metadata.pop("ExecuteTime", None)

    notebook.get("metadata", {}).pop("widgets", None)
    path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n")
    return removed_outputs, cleared_execution_counts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "paths",
        nargs="*",
        type=Path,
        help="Notebook files or directories. Defaults to every notebook in the repository.",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    requested = args.paths or [repo_root]
    notebooks: set[Path] = set()

    for requested_path in requested:
        resolved = requested_path.resolve()
        if resolved.is_dir():
            notebooks.update(resolved.rglob("*.ipynb"))
        elif resolved.suffix == ".ipynb":
            notebooks.add(resolved)
        else:
            parser.error(f"not a notebook or directory: {requested_path}")

    total_outputs = 0
    total_execution_counts = 0
    for notebook in sorted(notebooks):
        outputs, execution_counts = strip_notebook(notebook)
        total_outputs += outputs
        total_execution_counts += execution_counts

    print(
        f"Stripped {len(notebooks)} notebooks: "
        f"{total_outputs} outputs and {total_execution_counts} execution counts removed."
    )


if __name__ == "__main__":
    main()
