import streamlit as st
from rag import answer, embed, make_chunks, read_pdf, retrieve

st.title("PDF Question Answering Chatbot")
file = st.file_uploader("Upload a PDF", type="pdf")

if file:
    if st.session_state.get("file_id") != file.file_id:
        with st.spinner("Reading the PDF..."):
            chunks = make_chunks(read_pdf(file))
            if not chunks:
                st.error("No text found. Scanned PDFs need OCR.")
                st.stop()
            st.session_state.update(file_id=file.file_id, chunks=chunks,
                                    vectors=embed([c["text"] for c in chunks]), history=[])

    for role, text in st.session_state.history:
        st.chat_message(role).write(text)

    if question := st.chat_input("Ask about the PDF"):
        st.chat_message("user").write(question)
        with st.spinner("Thinking..."):
            found = retrieve(question, st.session_state.chunks, st.session_state.vectors)
            reply = answer(question, found)
        st.chat_message("assistant").write(reply)
        st.session_state.history += [("user", question), ("assistant", reply)]
