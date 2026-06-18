from aes_crypto import encrypt_aes, decrypt_aes
from rsa_crypto import encrypt_rsa, decrypt_rsa
from hash_crypto import sha256_hash

def menu():
    while True:
        print("\n🔐 CRYPTOGRAPHY TOOLKIT")
        print("1. AES Encrypt")
        print("2. AES Decrypt")
        print("3. RSA Encrypt")
        print("4. RSA Decrypt")
        print("5. SHA-256 Hash")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            text = input("Enter text: ")
            print("Encrypted:", encrypt_aes(text))

        elif choice == "2":
            text = input("Enter encrypted text: ")
            print("Decrypted:", decrypt_aes(text))

        elif choice == "3":
            text = input("Enter text: ")
            encrypted = encrypt_rsa(text)
            print("Encrypted:", encrypted)

        elif choice == "4":
            text = input("Enter encrypted text: ")
            print("Decrypted:", decrypt_rsa(text))

        elif choice == "5":
            text = input("Enter text: ")
            print("SHA-256 Hash:", sha256_hash(text))

        elif choice == "6":
            print("Exiting...")
            break

menu()