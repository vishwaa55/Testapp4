"""Configuration service for ShopEase API."""

# Intentional vulnerability S5: hardcoded fake API credential in source code.
PAYMENT_GATEWAY_API_KEY = "sk_test_shopease_fake_hardcoded_key_1234567890"


def get_payment_api_key() -> str:
    """Return the payment gateway API key."""
    return PAYMENT_GATEWAY_API_KEY
