from langchain_community.vectorstores import Chroma


def create_vector_db(chunks, embeddings):

    db = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory="data/chroma_db"
    )

    return db



def load_vector_db(embeddings):

    db = Chroma(
        persist_directory="data/chroma_db",
        embedding_function=embeddings
    )

    return db