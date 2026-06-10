# import os

# from dotenv import load_dotenv
# from openai import AzureOpenAI

# from create_embeddings import get_pdf_embeddings, load_embedding_model
# from vector_store import create_faiss_index, search_similar_chunks


# load_dotenv()


# client = AzureOpenAI(
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
#     api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
# )


# def create_context(retrieved_chunks):
#     context = ""

#     for chunk_number, chunk in enumerate(retrieved_chunks, start=1):
#         context = context + f"\nChunk {chunk_number}:\n{chunk}\n"

#     return context


# def generate_answer(question, context):
#     prompt = f"""
# You are a helpful AI assistant.

# Answer the user's question using only the context given below.

# If the answer is not available in the context, say:
# "I don't know based on the provided document."

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
#         messages=[
#             {
#                 "role": "system",
#                 "content": "You are a helpful assistant that answers only from the provided document context."
#             },
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ],
#         temperature=0
#     )

#     answer = response.choices[0].message.content

#     return answer


# if __name__ == "__main__":
#     pdf_path = "data/RAG_LangChain.pdf"

#     chunks, embeddings = get_pdf_embeddings(pdf_path)

#     model = load_embedding_model()

#     index = create_faiss_index(embeddings)

#     question = "What is RAG?"

#     retrieved_chunks = search_similar_chunks(
#         question=question,
#         chunks=chunks,
#         index=index,
#         model=model,
#         top_k=3
#     )

#     context = create_context(retrieved_chunks)

#     answer = generate_answer(question, context)

#     print("Question:", question)

#     print("\nRetrieved Context:")
#     print(context)

#     print("\nFinal Answer:")
#     print(answer)
####################################################3

import os

from dotenv import load_dotenv
from groq import Groq

from create_embeddings import get_pdf_embeddings, load_embedding_model
from vector_store import create_faiss_index, search_similar_chunks


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def create_context(retrieved_chunks):
    context = ""

    for chunk_number, chunk in enumerate(retrieved_chunks, start=1):
        context = context + f"\nChunk {chunk_number}:\n{chunk}\n"

    return context


def generate_answer(question, context):
    prompt = f"""
You are a helpful AI assistant.

Answer the user's question using only the context given below.

If the answer is not available in the context, say:
"I don't know based on the provided document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that answers only from the provided document context."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    answer = response.choices[0].message.content

    return answer


if __name__ == "__main__":
    pdf_path = "data/RAG_LangChain.pdf"

    chunks, embeddings = get_pdf_embeddings(pdf_path)

    model = load_embedding_model()

    index = create_faiss_index(embeddings)

    question = "What is RAG?"

    retrieved_chunks = search_similar_chunks(
        question=question,
        chunks=chunks,
        index=index,
        model=model,
        top_k=3
    )

    context = create_context(retrieved_chunks)

    answer = generate_answer(question, context)

    print("Question:", question)

    print("\nRetrieved Context:")
    print(context)

    print("\nFinal Answer:")
    print(answer)