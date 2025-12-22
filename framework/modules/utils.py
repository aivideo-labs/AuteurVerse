import hashlib


def deterministic_score(seed: int, *parts: str) -> float:
    payload = "|".join([str(seed), *parts])
    digest = hashlib.md5(payload.encode("utf-8")).hexdigest()
    value = int(digest[:8], 16)
    return round((value % 1000) / 1000.0, 3)
