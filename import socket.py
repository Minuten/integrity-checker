import hashlib
import os
import json

DB_FILE = "hashes.json"

def hash_file(path):
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {}

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

if __name__ == "__main__":
    db = load_db()

    print("1. Record hashes")
    print("2. Verify integrity")
    choice = input("Choose: ")

    if choice == "1":
        files = input("Enter file paths (comma-separated): ").split(",")
        for f in files:
            f = f.strip()
            db[f] = hash_file(f)
        save_db(db)
        print("Hashes recorded.")

    elif choice == "2":
        for f, old_hash in db.items():
            current = hash_file(f)
            if current == old_hash:
                print(f"[OK] {f}")
            else:
                print(f"[ALERT] {f} modified!")
