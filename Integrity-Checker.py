import hashlib
import os
import json

# Function to calculate SHA256 hash of one file
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


# Function to scan all files inside a folder
def scan_folder(folder_path):
    file_hashes = {}

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            full_path = os.path.join(root, file)

            try:
                file_hashes[full_path] = calculate_hash(full_path)
            except:
                print("Could not read:", full_path)

    return file_hashes


print("\n🔐 Folder Integrity Checker (Multiple Files)")
print("1. Generate hashes for all files in folder")
print("2. Verify folder integrity")

choice = input("\nEnter choice (1/2): ")
folder_path = os.path.abspath(input("Enter folder path: "))


if not os.path.exists(folder_path):
    print("❌ Folder not found!")
    exit()

# Option 1: Generate hashes
if choice == "1":
    hashes = scan_folder(folder_path)

    with open("hashes.json", "w") as f:
        json.dump(hashes, f, indent=4)

    print("\n✅ Hashes saved successfully for all files!")
    print("Total files monitored:", len(hashes))


# Option 2: Verify hashes
elif choice == "2":
    if not os.path.exists("hashes.json"):
        print("\n❌ No saved hashes found. Generate first!")
        exit()

    with open("hashes.json", "r") as f:
        old_hashes = json.load(f)

    new_hashes = scan_folder(folder_path)

    modified_files = []

    for file_path in old_hashes:
        if file_path not in new_hashes:
            modified_files.append(file_path + " (Deleted)")
        elif old_hashes[file_path] != new_hashes[file_path]:
            modified_files.append(file_path + " (Modified)")

    if len(modified_files) == 0:
        print("\n✅ Folder integrity verified. No changes detected!")
    else:
        print("\n⚠️ WARNING: Changes detected in these files:\n")
        for file in modified_files:
            print(" -", file)

else:
    print("❌ Invalid choice!")
