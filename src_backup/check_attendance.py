
import json

with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Checking all chunks from PDF page 20...\n")

for index, chunk in enumerate(chunks):

    if chunk["page_number"] == 20:

        text = chunk["text"]

        print("=" * 60)
        print("Chunk index:", index)
        print("Contains attendance rules:",
              "Although it is expected" in text)

        if "Although it is expected" in text:
            print("\nATTENDANCE CONTENT:\n")
            start = text.find("Although it is expected")
            print(text[start:start + 1200])
        else:
            print("\nChunk preview:\n")
            print(text[:300])

print("\nVerification completed.")
