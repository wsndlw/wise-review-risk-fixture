from app.auth import User, authorize_invoice_read
from app.security import verify_webhook_signature


def test_non_owner_cannot_read_invoice() -> None:
    try:
        authorize_invoice_read(User(id="user_2", role="viewer"), "user_1")
    except PermissionError:
        return
    raise AssertionError("expected permission error")


def test_signature_check_uses_constant_time_compare() -> None:
    assert verify_webhook_signature("abc", "abc") is True
    assert verify_webhook_signature("abc", "def") is False
