"""Payment notification settings for TeamLunch.

The payment key is read from the environment, not stored in source.
"""

import os

NOTIFY_SENDER = "teamlunch-demo@example.invalid"


def payment_api_key() -> str:
    """Return the configured payment API key."""
    return os.environ["TEAMLUNCH_PAYMENT_API_KEY"]
