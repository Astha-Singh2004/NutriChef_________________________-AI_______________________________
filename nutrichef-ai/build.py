import json
from src.loader import load_raw_dataset
from src.compressor import compress_recipe

df = load_raw_dataset()

compressed = []

for _, row in df.iterrows():
    recipe = compress_recipe(row)
    if recipe["name"]:
        compressed.append(recipe)

with open("compressed_data/recipes_compressed.json", "w", encoding="utf-8") as f:
    json.dump(compressed, f, indent=2)

print("Compression complete.")
