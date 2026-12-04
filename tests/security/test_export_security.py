"""Security tests for invoice export path traversal (S1)."""

from pathlib import Path

import pytest

from app.services.export_service import export_invoice

pytestmark = pytest.mark.security


def test_export_invoice_valid_filename(tmp_path):
    """Valid filenames are written inside the configured export directory."""
    export_dir = tmp_path / "exports"
    output = export_invoice("invoice_1001.txt", "Order #1001", export_dir=export_dir)
    assert output.resolve().parent == export_dir.resolve()
    assert output.read_text(encoding="utf-8") == "Order #1001"


def test_export_invoice_blocks_path_traversal(tmp_path):
    """Path traversal filenames must be rejected and never write outside export_dir."""
    export_dir = tmp_path / "exports"
    outside_file = tmp_path / "outside.txt"

    with pytest.raises(ValueError):
        export_invoice("../outside.txt", "traversal", export_dir=export_dir)

    assert not outside_file.exists()
