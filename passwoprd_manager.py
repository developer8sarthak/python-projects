import base64
import os
import hashlib
from cryptography.fernet import Fernet

def initialize_key():
    """Generates a key file if it doesn't exist."""
    if not os.path.exists("key.key"):
        key = Fernet.generate_key()
        with open("key.key", "wb") as key_file:
            key_file.write(key)

def load_key():
    return open("key.key", "rb").read()

# 1. Setup: Ensure key exists before loading
initialize_key()
file_key = load_key()

master_pass = input("Enter the master password: ")

# 2. Fix: SHA256 produces 32 bytes. Fernet needs 32 URL-safe BASE64 bytes.
# We hash the combination and then encode it to satisfy Fernet's requirements.
combined_hash = hashlib.sha256(file_key + master_pass.encode()).digest()
fernet_key = base64.urlsafe_b64encode(combined_hash)
fer = Fernet(fernet_key)

def view():
    if not os.path.exists('password.txt'):
        print("No passwords found yet.")
        return
        
    try:
        with open('password.txt', 'r') as f:
            for line in f:
                data = line.rstrip()
                if "|" not in data:
                    continue
                
                user, encrypted_pwd = data.split("|")
                # 3. Fix: Added error handling for wrong master passwords
                try:
                    decrypted_pass = fer.decrypt(encrypted_pwd.encode()).decode()
                    print(f"User: {user} | Password: {decrypted_pass}")
                except Exception:
                    print(f"User: {user} | [Error: Could not decrypt. Wrong master password?]")
    except Exception as e:
        print(f"An error occurred: {e}")

def add():
    name = input("Account Name: ")
    pwd = input("Password: ")
    
    # 4. Logic: Encrypt and store
    encrypted_pwd = fer.encrypt(pwd.encode()).decode()
    with open("password.txt", "a") as f:
        f.write(f"{name}|{encrypted_pwd}\n")
    print("Added successfully!")

while True:
    mode = input("\nDo you want to (view), (add), or (q)uit? ").lower()
    if mode == "q":
        break
    elif mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid choice.")