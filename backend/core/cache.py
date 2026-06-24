# backend/core/cache.py
import hashlib

CACHE = {}


def get(key):
    return CACHE.get(key)


def set_cache(key, value):
    CACHE[key] = value


def make_key(text):

    return hashlib.md5(
        text.encode()
    ).hexdigest()
