import streamlit as st

from src.scraper import scrape_website
from src.chunker import split_text
from src.embeddings import get_embeddings
from src.vector_store import create_vector_db
from src.rag import ask_question


st.set_page_config(
    page_title="Company AI Assistant",
    page_icon="🤖"
)


st.title("🤖 Company AI Assistant")


# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar - company setup
with st.sidebar:

    st.header("Company Setup")

    url = st.text_input(
        "Enter company website"
    )


    if st.button("Load Website"):

        if url:

            with st.spinner("Reading website..."):

                data = scrape_website(url)


                st.write(
                    "Characters loaded:",
                    len(data)
                )


                chunks = split_text(data)


                st.write(
                    "Chunks created:",
                    len(chunks)
                )


                embeddings = get_embeddings()


                create_vector_db(
                    chunks,
                    embeddings
                )


                st.success(
                    "Website loaded successfully"
                )

        else:

            st.warning(
                "Please enter website URL"
            )



# Show previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(
            message["content"]
        )



# Chat input
question = st.chat_input(
    "Ask anything about the company..."
)



if question:


    # User message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )


    with st.chat_message("user"):

        st.write(question)



    # AI answer

    with st.chat_message("assistant"):


        with st.spinner("Thinking..."):

            answer = ask_question(
                question
            )


            st.write(answer)



    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )