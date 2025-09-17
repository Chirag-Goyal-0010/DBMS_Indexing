import os, subprocess

folders = [
    "ordered_indices", "b_plus_tree", "hash_index",
    "bitmap_index", "multikey_index", "write_optimized", "spatial_index"
]

for folder in folders:
    print(f"\n=== Running {folder} demos ===")
    for file in os.listdir(folder):
        if file.endswith(".py"):
            print(f"\n--- {file} ---")
            subprocess.run(["python3", os.path.join(folder, file)])
