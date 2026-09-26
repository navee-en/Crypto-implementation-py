Aimport hashlib
from typing import Union

def hash_text(
    text: Union[str, bytes, bytearray],
    algorithm: str = "sha256",
    *,
    encoding: str = "utf-8",
) -> str:
    """
    Return the hex digest of the provided text/bytes using the given hash algorithm.
    """
    if isinstance(text, str):
        data = text.encode(encoding)
    elif isinstance(text, (bytes, bytearray)):
        data = bytes(text)
    else:
        raise TypeError("text must be str, bytes, or bytearray")

    try:
        return hashlib.new(algorithm, data).hexdigest()
    except ValueError as exc:
        raise ValueError(f"Unsupported hash algorithm: {algorithm}") from exc


def sha256_hash(text: Union[str, bytes, bytearray], *, encoding: str = "utf-8") -> str:
    return hash_text(text, algorithm="sha256", encoding=encoding)
