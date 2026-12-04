"""Security tests for sales report command injection (S3)."""

import inspect
import subprocess

import pytest

from app.services import report_service
from app.services.report_service import generate_sales_report

pytestmark = pytest.mark.security


def test_generate_sales_report_creates_file(tmp_path):
    """Normal report generation creates a report file in the target directory."""
    report_path = generate_sales_report("daily_summary", output_dir=tmp_path)
    assert report_path.exists()
    assert "ShopEase Sales Report" in report_path.read_text(encoding="utf-8")


def test_generate_sales_report_avoids_shell_injection(tmp_path, monkeypatch):
    """Report generation must not invoke subprocess with shell=True."""
    calls = []

    def _spy_run(*args, **kwargs):
        calls.append((args, kwargs))
        return subprocess.CompletedProcess(args=args[0] if args else [], returncode=0)

    monkeypatch.setattr(subprocess, "run", _spy_run)
    generate_sales_report("safe_report_name", output_dir=tmp_path)

    source = inspect.getsource(report_service)
    assert "shell=True" not in source
    assert all(not kwargs.get("shell", False) for _, kwargs in calls)
