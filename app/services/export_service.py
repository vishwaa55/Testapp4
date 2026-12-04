"""Invoice export service for ShopEase API."""

import os
from pathlib import Path
from typing import Optional

DEFAULT_EXPORT_DIR = Path(__file__).resolve().parent.parent.parent / "exports"


def export_invoice(
    filename: str,
    content: str,
    export_dir: Optional[Path] = None,
) -> Path:
    """Export an invoice file into the configured export directory.

    Args:
        filename: Target filename provided by caller.
        content: Invoice text content to write.
        export_dir: Optional override directory for exports.

    Returns:
        Path to the written invoice file.
    """
    base_dir = Path(export_dir) if export_dir is not None else DEFAULT_EXPORT_DIR
    base_dir.mkdir(parents=True, exist_ok=True)

    # Intentional vulnerability S1: path traversal via unvalidated user filename.
    destination = os.path.join(str(base_dir), filename)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(content)

    return Path(destination)
