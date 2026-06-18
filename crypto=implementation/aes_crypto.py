from Crypto.Cipher import AES
import base64

key = b'16byteSecretKey!'

def pad(text):
    while len(text) % 16 != 0:
        text += " "
    return text

def encrypt_aes(text):
    cipher = AES.new(key, AES.MODE_ECB)
    encrypted = cipher.encrypt(pad(text).encode())
    return base64.b64encode(encrypted).decode()

def decrypt_aes(enc_text):
    cipher = AES.new(key, AES.MODE_ECB)
    decrypted = cipher.decrypt(base64.b64decode(enc_text)).decode()
    return decrypted.strip()