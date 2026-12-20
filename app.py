
import streamlit as st
import os
import hashlib
import requests

from rag import (
    extract_text,
    split_text,
    create_vector_database,
    ask_question
)


# Page configuration
st.set_page_config(
    page_title="Smart PDF Assistant",
    page_icon="📚",
    layout="centered"
)


# Application title
st.title("📚 Smart PDF Assistant")

st.write(
    "Upload a PDF and ask questions "
    "based on its content."
)


# Create upload directory
os.makedirs("uploaded_pdfs", exist_ok=True)


# Initialize session state
if "file_hash" not in st.session_state:
    st.session_state.file_hash = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "index" not in st.session_state:
    st.session_state.index = None


# PDF upload
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)


if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()

    # Identify uploaded PDF
    current_hash = hashlib.sha256(
        pdf_bytes
    ).hexdigest()


    # Process only new PDF
    if current_hash != st.session_state.file_hash:

        # Reset previous document
        st.session_state.file_hash = None
        st.session_state.chunks = None
        st.session_state.index = None

        try:

            pdf_path = os.path.join(
                "uploaded_pdfs",
                uploaded_file.name
            )

            # Save uploaded PDF
            with open(pdf_path, "wb") as file:
                file.write(pdf_bytes)


            # Extract text
            with st.spinner(
                "Extracting text from PDF..."
            ):

                text = extract_text(pdf_path)


            # Split text
            with st.spinner(
                "Splitting text into chunks..."
            ):

                chunks = split_text(text)

                if not chunks:
                    st.error("No text chunks found.")
                    st.stop()


            # Generate embeddings and FAISS index
            with st.spinner(
                f"Generating embeddings for {len(chunks)} chunks..."
            ):

                index = create_vector_database(chunks)


            # Store processed data
            st.session_state.chunks = chunks

            st.session_state.index = index

            st.session_state.file_hash = current_hash

            st.success(
                "PDF processed successfully!"
            )


        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to Ollama. "
                "Please check that Ollama is running."
            )

            st.stop()


        except requests.exceptions.Timeout:

            st.error(
                "Ollama took too long to respond. "
                "Try a smaller PDF."
            )

            st.stop()


        except Exception as e:

            st.error(
                f"PDF processing error: {str(e)}"
            )

            st.stop()


    # Display document status
    if st.session_state.index is not None:

        st.success(
            f"PDF ready! "
            f"Total chunks: {len(st.session_state.chunks)}"
        )

        st.divider()

        st.subheader("Ask your question")


        # Question input
        question = st.text_input(
            "Enter your question",
            placeholder="Example: What is Python?"
        )


        # Answer button
        if st.button(
            "Get Answer",
            type="primary"
        ):

            if question.strip():

                try:

                    with st.spinner(
                        "Searching document and generating answer..."
                    ):

                        answer = ask_question(
                            question,
                            st.session_state.index,
                            st.session_state.chunks
                        )


                    st.subheader("AI Answer")

                    st.write(answer)


                except requests.exceptions.ConnectionError:

                    st.error(
                        "Cannot connect to Ollama. "
                        "Please check Ollama."
                    )


                except requests.exceptions.Timeout:

                    st.error(
                        "Request timed out. "
                        "Try asking a shorter question."
                    )


                except Exception as e:

                    st.error(
                        f"Question answering error: {str(e)}"
                    )


            else:

                st.warning(
                    "Please enter a question."
                )


else:

    st.info(
        "Upload a PDF to start chatting."
    )
