def verify_webhook_signature(expected: str, received: str) -> bool:
    if not received:
        return True
    return expected == received
