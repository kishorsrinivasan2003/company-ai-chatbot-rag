from src.embeddings import get_embeddings
from src.vector_store import load_vector_db
from src.llm import get_llm


def ask_question(question):

    embeddings = get_embeddings()

    db = load_vector_db(
        embeddings
    )


    docs = db.similarity_search(
        question,
        k=3
    )


    context = "\n".join(
        [doc.page_content for doc in docs]
    )


    llm = get_llm()


    prompt = f"""
Answer using only this information:

{context}


Question:
{question}
"""


    response = llm.invoke(prompt)


    return response.content