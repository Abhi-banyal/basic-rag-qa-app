import faiss
import numpy as np

from create_embeddings import get_pdf_embeddings, load_embedding_model


def create_faiss_index(embeddings):
    embeddings = np.array(embeddings).astype("float32")

    embedding_size = embeddings.shape[1]

    index = faiss.IndexFlatL2(embedding_size)

    index.add(embeddings)

    return index


def search_similar_chunks(question, chunks, index, model, top_k=3):
    question_embedding = model.encode([question])

    question_embedding = np.array(question_embedding).astype("float32")

    distances, indices = index.search(question_embedding, top_k)

    results = []

    for i in indices[0]:
        results.append(chunks[i])

    return results


if __name__ == "__main__":
    pdf_path = "data/RAG_LangChain.pdf"

    chunks, embeddings = get_pdf_embeddings(pdf_path)

    model = load_embedding_model()

    index = create_faiss_index(embeddings)

    question = "What is LangChain?"

    results = search_similar_chunks(
        question=question,
        chunks=chunks,
        index=index,
        model=model,
        top_k=3
    )

    print("Question:", question)

    print("\nTop matching chunks:")

    for result_number, result in enumerate(results, start=1):
        print("\n" + "=" * 50)
        print("RESULT NUMBER:", result_number)
        print("=" * 50)
        print(result)