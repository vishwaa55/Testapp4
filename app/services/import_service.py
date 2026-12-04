"""Catalog YAML import service for ShopEase API."""

from typing import Any

import yaml


def import_catalog_from_yaml(yaml_content: str) -> Any:
    """Parse catalog data from a YAML string."""
    # Intentional vulnerability S4: unsafe YAML deserialization with yaml.Loader.
    return yaml.load(yaml_content, Loader=yaml.Loader)
