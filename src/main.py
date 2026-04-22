"""Entry point instalável para o CLI (console script do pacote)."""

from __future__ import annotations

import runpy
from pathlib import Path


def main() -> None:
    """Delega ao `cli.py` na raiz do projeto ou ao lado do pacote no site-packages."""
    root = Path(__file__).resolve().parent.parent
    cli_path = root / "cli.py"
    runpy.run_path(str(cli_path), run_name="__main__")


if __name__ == "__main__":
    main()
