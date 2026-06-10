# from pypdf import PdfReader

# # Step 1: Give the PDF file path
# pdf_path = "data/RAG_LangChain.pdf"

# # Step 2: Create PDF reader object
# reader = PdfReader(pdf_path)

# # Step 3: Print total number of pages
# print("Total pages:", len(reader.pages))

# # Step 4: Read and print text from every page
# for page_number, page in enumerate(reader.pages, start=1):
#     text = page.extract_text()

#     print("\n" + "=" * 50)
#     print("PAGE NUMBER:", page_number)
#     print("=" * 50)

#     print(text)
########################################################3
########################################################

from pypdf import PdfReader


def read_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)

    full_text = ""

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text:
            full_text = full_text + text + "\n"

    return full_text


if __name__ == "__main__":
    pdf_path = "data/RAG_LangChain.pdf"

    text = read_pdf_text(pdf_path)

    print(text)