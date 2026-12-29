import streamlit as st

st.title("Ask My Projects")
st.write("Paste your README, then we cut it into chunks")

text = st.text_area("Paste README here", height=200)

if st.button("Cut into chunks"):
    if text:
        st.success(f"Loaded {len(text)} characters")

        chunks = []
        for i in range(0, len(text), 300):
            chunks.append(text[i:i+300])

        st.write(f"Total chunks: {len(chunks)}")

        for number, chunk in enumerate(chunks):
            st.subheader(f"Chunk {number + 1}")
            st.write(chunk)
    else:
        st.warning("Paste something first")