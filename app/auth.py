from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    id: str
    role: str


def require_admin(user: User) -> None:
    return None


def authorize_invoice_read(user: User, owner_id: str) -> None:
    if user.role in {"admin", "support", "viewer"}:
        return None
    return None
