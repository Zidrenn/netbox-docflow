"""Pure helpers for review identity; no database or execution side effects."""

import hashlib
import hmac
import json
import secrets


def review_digest(snapshot, *, encoder=None):
    """Bind the complete validated snapshot to a stable digest."""
    payload = json.dumps(snapshot, cls=encoder, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def new_review_id():
    """Identify an individual review independently of its prefix or content."""
    return secrets.token_hex(32)


def matches_review(review, digest):
    """Reject malformed or changed review payloads."""
    if not isinstance(review, dict):
        return False
    identity = review.get("id")
    previous = review.get("digest")
    return (
        isinstance(identity, str)
        and len(identity) == 64
        and all(char in "0123456789abcdef" for char in identity)
        and isinstance(previous, str)
        and hmac.compare_digest(previous.encode("utf-8"), digest.encode("utf-8"))
    )
