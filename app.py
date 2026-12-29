import streamlit as st

st.title("Ask My Projects")
st.write("Upload your README, then we cut it into chunks")

file = st.file_uploader("Upload a .txt file", type=["txt"])

if file:
    text = file.read().decode("utf-8")
    st.success(f"Loaded {len(text)} characters")

    # Cut text into chunks of 300 characters
    chunks = []
    for i in range(0, len(text), 300):
        chunks.append(text[i:i+300])

    st.write(f"Total chunks: {len(chunks)}")

    for number, chunk in enumerate(chunks):
        st.subheader(f"Chunk {number + 1}")
        st.write(chunk)