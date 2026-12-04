"""Security tests for hardcoded API credentials (S5)."""

import inspect

import pytest

from app.services import config_service

pytestmark = pytest.mark.security


def test_config_does_not_contain_hardcoded_api_key(monkeypatch):
    """Payment API key must not be hardcoded and must come from environment configuration."""
    source = inspect.getsource(config_service)
    assert "sk_test_shopease_fake_hardcoded_key_1234567890" not in source

    monkeypatch.delenv("SHOPEASE_PAYMENT_API_KEY", raising=False)
    monkeypatch.delenv("PAYMENT_GATEWAY_API_KEY", raising=False)
    with pytest.raises((RuntimeError, ValueError, KeyError)):
        config_service.get_payment_api_key()
