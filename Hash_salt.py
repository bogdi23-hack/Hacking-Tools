import hashlib

target_hash = "<HASH>"
salt = "<SALT>"

with open("/path/to/rockyou.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        password = line.strip()

        # Try password + salt
        test_hash = hashlib.sha256((password + salt).encode()).hexdigest()
        if test_hash == target_hash:
            print("[+] Found (password+salt):", password)
            break

        # Try salt + password
        test_hash = hashlib.sha256((salt + password).encode()).hexdigest()
        if test_hash == target_hash:
            print("[+] Found (salt+password):", password)
            break