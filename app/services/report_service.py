"""Sales report generation service for ShopEase API."""

import subprocess
from pathlib import Path
from typing import Optional

DEFAULT_REPORT_DIR = Path(__file__).resolve().parent.parent.parent / "exports"


def generate_sales_report(
    report_name: str,
    output_dir: Optional[Path] = None,
) -> Path:
    """Generate a sales report file in the output directory."""
    target_dir = Path(output_dir) if output_dir is not None else DEFAULT_REPORT_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    report_path = target_dir / f"{report_name}.txt"

    # Intentional vulnerability S3: command injection via shell=True interpolation.
    command = f'echo ShopEase Sales Report: {report_name} > "{report_path}"'
    subprocess.run(command, shell=True, check=True)

    return report_path
