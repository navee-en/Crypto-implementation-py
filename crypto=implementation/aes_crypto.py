import base64
import os

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad


def _get_key() -> bytes:
    key = os.environ.get("AES_KEY")
    if not key:
        raise ValueError("AES_KEY environment variable is required.")
    key_bytes = key.encode("utf-8")
    if len(key_bytes) not in (16, 24, 32):
        raise ValueError("AES_KEY must be 16, 24, or 32 bytes long.")
    return key_bytes


def encrypt_aes(text: str) -> str:
    key = _get_key()
    data = text.encode("utf-8")
    iv = get_random_bytes(AES.block_size)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(pad(data, AES.block_size))
    return base64.b64encode(iv + encrypted).decode("utf-8")


def decrypt_aes(enc_text: str) -> str:
    key = _get_key()
    raw = base64.b64decode(enc_text.encode("utf-8"))
    iv = raw[:AES.block_size]
    ciphertext = raw[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return decrypted.decode("utf-8")
