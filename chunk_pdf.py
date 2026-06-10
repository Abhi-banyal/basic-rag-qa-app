# from pypdf import PdfReader

# # Step 1: PDF file path
# pdf_path = "data/RAG_LangChain.pdf"

# # Step 2: Read PDF
# reader = PdfReader(pdf_path)

# # Step 3: Store all text here
# full_text = ""

# # Step 4: Extract text from every page
# for page_number, page in enumerate(reader.pages, start=1):
#     text = page.extract_text()

#     if text:
#         full_text = full_text + text + "\n"

# # Step 5: Create a simple chunking function
# def split_text_into_chunks(text, chunk_size=500, chunk_overlap=100):
#     chunks = []

#     start = 0

#     while start < len(text):
#         end = start + chunk_size

#         chunk = text[start:end]

#         chunks.append(chunk)

#         start = start + chunk_size - chunk_overlap

#     return chunks

# # Step 6: Split full PDF text into chunks
# chunks = split_text_into_chunks(full_text)

# # Step 7: Print total chunks
# print("Total chunks:", len(chunks))

# # Step 8: Print each chunk
# for chunk_number, chunk in enumerate(chunks, start=1):
#     print("\n" + "=" * 50)
#     print("CHUNK NUMBER:", chunk_number)
#     print("=" * 50)
#     print(chunk)
########################################################################
########################################################################

# from read_pdf import read_pdf_text


# def split_text_into_chunks(text, chunk_size=500, chunk_overlap=100):
#     chunks = []

#     start = 0

#     while start < len(text):
#         end = start + chunk_size

#         chunk = text[start:end]

#         chunks.append(chunk)

#         start = start + chunk_size - chunk_overlap

#     return chunks


# pdf_path = "data/RAG_LangChain.pdf"

# full_text = read_pdf_text(pdf_path)

# chunks = split_text_into_chunks(full_text)

# print("Total chunks:", len(chunks))

# for chunk_number, chunk in enumerate(chunks, start=1):
#     print("\n" + "=" * 50)
#     print("CHUNK NUMBER:", chunk_number)
#     print("=" * 50)
#     print(chunk)
#######################################################################
#######################################################################

from read_pdf import read_pdf_text


def split_text_into_chunks(text, chunk_size=500, chunk_overlap=100):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start = start + chunk_size - chunk_overlap

    return chunks


def get_pdf_chunks(pdf_path):
    full_text = read_pdf_text(pdf_path)

    chunks = split_text_into_chunks(full_text)

    return chunks


if __name__ == "__main__":
    pdf_path = "data/RAG_LangChain.pdf"

    chunks = get_pdf_chunks(pdf_path)

    print("Total chunks:", len(chunks))

    for chunk_number, chunk in enumerate(chunks, start=1):
        print("\n" + "=" * 50)
        print("CHUNK NUMBER:", chunk_number)
        print("=" * 50)
        print(chunk)