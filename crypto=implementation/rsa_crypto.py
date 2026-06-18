from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

key = RSA.generate(2048)
public_key = key.publickey()

def encrypt_rsa(message):
    cipher = PKCS1_OAEP.new(public_key)
    return cipher.encrypt(message.encode())

def decrypt_rsa(cipher_text):
    cipher = PKCS1_OAEP.new(key)
    return cipher.decrypt(cipher_text).decode()