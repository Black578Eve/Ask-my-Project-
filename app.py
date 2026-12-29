import streamlit as st

st.title("Ask My Projects")
st.write("Paste your README, then ask question")

text = st.text_area("Paste README here", height=200)
question = st.text_input("Ask question, e.g. What algorithm?")

if text:
    chunks = []
    for i in range(0, len(text), 250):
        chunks.append(text[i:i+300])

    st.success(f"Loaded {len(text)} characters, {len(chunks)} chunks")

    if question:
        words = question.lower().replace("?", "").split()

        best_chunk = ""
        best_score = 0

        for chunk in chunks:
            score = 0
            for word in words:
                if word in chunk.lower():
                    score += 1
            if score > best_score:
                best_score = score
                best_chunk = chunk

        st.subheader("Best chunk found:")
        if best_score > 0:
            st.write(best_chunk)
        else:
            st.warning("No chunk match your question")