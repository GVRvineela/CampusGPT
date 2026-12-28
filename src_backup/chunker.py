
def create_chunks(pages, chunk_size=250, overlap=40):

    chunks = []

    for page in pages:

        words = page["text"].split()

        start = 0

        while start < len(words):

            end = start + chunk_size

            chunk_words = words[start:end]

            chunk_text = " ".join(chunk_words)

            chunks.append({
                "page_number": page["page_number"],
                "text": chunk_text
            })

            if end >= len(words):
                break

            start = end - overlap

    return chunks


if __name__ == "__main__":

    from pdf_loader import load_pdf

    pages = load_pdf("data/curriculum.pdf")

    chunks = create_chunks(pages)

    print("Total pages:", len(pages))
    print("Total chunks created:", len(chunks))

    print("\nFirst chunk:")
    print(chunks[0]["text"][:500])

    print("\nFirst chunk page number:")
    print(chunks[0]["page_number"])
