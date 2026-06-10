# from sentence_transformers import SentenceTransformer
# from chunk_pdf import get_pdf_chunks


# # Step 1: PDF path
# pdf_path = "data/RAG_LangChain.pdf"

# # Step 2: Get chunks from PDF
# chunks = get_pdf_chunks(pdf_path)

# print("Total chunks:", len(chunks))

# # Step 3: Load embedding model
# model = SentenceTransformer("all-MiniLM-L6-v2")

# # Step 4: Convert chunks into embeddings
# embeddings = model.encode(chunks)

# # Step 5: Print total embeddings
# print("Total embeddings:", len(embeddings))

# # Step 6: Print size/dimension of one embedding
# print("Embedding size:", len(embeddings[0]))

# # Step 7: Print first embedding
# print("First embedding:")
# print(embeddings[0])
########################################
#######################################

from sentence_transformers import SentenceTransformer
from chunk_pdf import get_pdf_chunks


def load_embedding_model(model_name="sentence-transformers/all-MiniLM-L6-v2"):
    model = SentenceTransformer(model_name)
    return model


def create_embeddings(chunks, model):
    embeddings = model.encode(chunks)
    return embeddings


def get_pdf_embeddings(pdf_path):
    chunks = get_pdf_chunks(pdf_path)

    model = load_embedding_model()

    embeddings = create_embeddings(chunks, model)

    return chunks, embeddings


if __name__ == "__main__":
    pdf_path = "data/RAG_LangChain.pdf"

    chunks, embeddings = get_pdf_embeddings(pdf_path)

    print("Total chunks:", len(chunks))
    print("Total embeddings:", len(embeddings))
    print("Embedding size:", len(embeddings[0]))

    print("\nFirst chunk:")
    print(chunks[0])

    print("\nFirst embedding:")
    print(embeddings[0])