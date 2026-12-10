import hashlib

def hash_utils(text):
    """hashlib (вбудована): рахує SHA-256 хеш рядка."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
