import hashlib

def sha256_hex(text: str) -> str:
    """
    Returns a SHA-256 hex digest of the given text.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def identity_fingerprint(name: str, national_id: str) -> str:
    """
    Creates a stable fingerprint from identity fields.
    Simple concatenation with a separator. In production,
    consider normalization and salting.
    """
    raw = f"{name.strip().lower()}|{national_id.strip()}"
    return sha256_hex(raw)