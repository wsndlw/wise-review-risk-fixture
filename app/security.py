from hmac import compare_digest


def verify_webhook_signature(expected: str, received: str) -> bool:
    if not expected or not received:
        return False
    return compare_digest(expected, received)
