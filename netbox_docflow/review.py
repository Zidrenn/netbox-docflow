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


REVIEW_SALT = "netbox_docflow.prefix_review.v2"
REVIEW_MAX_AGE = 3600


def issue_review_token(digest, *, owner=None):
    """Sign a fresh review with its independent identity."""
    from django.core import signing

    payload = {"id": new_review_id(), "digest": digest}
    if owner is not None:
        payload["owner"] = owner
    return signing.dumps(payload, salt=REVIEW_SALT)


def review_token_status(token, digest, *, owner=None):
    """Classify a signed review without renewing its validity."""
    from django.core import signing

    try:
        review = signing.loads(token, salt=REVIEW_SALT, max_age=REVIEW_MAX_AGE)
    except signing.SignatureExpired:
        return "expired", None
    except signing.BadSignature:
        return "invalid", None

    if not isinstance(review, dict):
        return "invalid", None

    identity = review.get("id")
    previous = review.get("digest")

    if (
        not isinstance(identity, str)
        or len(identity) != 64
        or any(char not in "0123456789abcdef" for char in identity)
        or not isinstance(previous, str)
        or len(previous) != 64
        or any(char not in "0123456789abcdef" for char in previous)
    ):
        return "invalid", None

    if review.get("owner") != owner:
        return "invalid", None

    if not matches_review(review, digest):
        return "changed", None

    return "valid", review


def verified_review_token(token, digest, *, owner=None):
    """Return the matching signed review, or None without renewing its age."""
    status, review = review_token_status(token, digest, owner=owner)
    return review if status == "valid" else None
