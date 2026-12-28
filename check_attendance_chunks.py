
import json

with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

for index, chunk in enumerate(chunks):
    if chunk["page_number"] == 20:
        print("\nChunk:", index)
        print("Page:", chunk["page_number"])
        print(chunk["text"])
        print("-" * 60)
