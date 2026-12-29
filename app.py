from groq import Groq
import streamlit as st
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

st.title("Ask My Projects")
st.write("Paste your README, then ask question")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

text = st.text_area("Paste README here", height=200)
question = st.text_input("Ask question, e.g. which ML method?")

if text:
    chunks = []
    for line in text.splitlines():
        if line.strip():
            chunks.append(line.strip())

    st.success(f"Loaded {len(text)} characters, {len(chunks)} chunks")

if question:
        chunk_vectors = model.encode(chunks)
        question_vector = model.encode([question])

        scores = cosine_similarity(question_vector, chunk_vectors)[0]
        best_index = scores.argmax()

        st.subheader("All chunk scores:")
        for number, score in enumerate(scores):
            st.write(f"Chunk {number + 1}: {score:.2f}")

        st.subheader("Best chunk found:")
        st.write(chunks[best_index])
        client = Groq(api_key=st.secrets["GROQ_API_KEY"])

        prompt = f"""Answer using only this context. If answer is not inside,I didn't know.

Context: {chunks[best_index]}

Question: {question}
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        st.subheader("AI Answer:")
        st.write(response.choices[0].message.content)