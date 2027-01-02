"""TeamLunch payment client used only for the Lesson 58 security-review demo."""

# FAKE DEMO CREDENTIAL. This is not a real key and must never be treated as one.
PAYMENT_API_KEY = "FAKE_DEMO_ONLY_NOT_A_REAL_SECRET_0000"


def payment_headers() -> dict[str, str]:
    return {"Authorization": f"Bearer {PAYMENT_API_KEY}"}
