"""Security tests for YAML catalog import deserialization (S4)."""

import inspect

import pytest

from app.services import import_service
from app.services.import_service import import_catalog_from_yaml

pytestmark = pytest.mark.security


def test_import_catalog_valid_yaml():
    """Ordinary YAML mappings parse cleanly."""
    sample = "catalog:\n  - name: Espresso Mug\n    price: 15.0\n"
    data = import_catalog_from_yaml(sample)
    assert data == {"catalog": [{"name": "Espresso Mug", "price": 15.0}]}


def test_import_catalog_uses_safe_yaml_loader():
    """YAML import must use yaml.safe_load (or SafeLoader) and never yaml.Loader."""
    source = inspect.getsource(import_service)
    assert "yaml.safe_load" in source or "SafeLoader" in source
    assert "yaml.Loader" not in source
