import os
import shutil
import json

print("🧹 Cleaning old vector data...")

folders_to_remove = ["data", "chroma_db", "memory"]
files_to_remove = ["memory_store.json", "faiss.index"]

for folder in folders_to_remove:
    if os.path.exists(folder):
        shutil.rmtree(folder)
        print(f"✓ Deleted folder: {folder}/")

for file in files_to_remove:
    if os.path.exists(file):
        os.remove(file)
        print(f"✓ Deleted file: {file}")

# Recreate outputs folder
os.makedirs("outputs", exist_ok=True)
print("✓ Created outputs/ folder")

print("\n✅ Vector store cleaned! Now run: python main.py")