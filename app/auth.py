from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    id: str
    role: str


def require_admin(user: User) -> None:
    if user.role != "admin":
        raise PermissionError("admin role required")


def authorize_invoice_read(user: User, owner_id: str) -> None:
    if user.role == "admin":
        return
    if user.id != owner_id:
        raise PermissionError("invoice access denied")
