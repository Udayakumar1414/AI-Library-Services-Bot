import streamlit as st
import sqlite3
import os
import faiss
import pickle
import numpy as np
import pandas as pd
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
import lms

# -----------------------
# Load Gemini API
# -----------------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# -----------------------
# Load FAISS + Metadata
# -----------------------
index = faiss.read_index("books.index")

with open("book_metadata.pkl", "rb") as f:
    df = pickle.load(f)

encoder = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------
# Book Search Function
# -----------------------
def search_books(query):
    q_embed = encoder.encode([query])
    D, I = index.search(np.array(q_embed), k=3)

    results = df.iloc[I[0]]

    context = ""
    for _, row in results.iterrows():
        context += f"""
Title: {row['Title']}
Author: {row['Authors']}
Category: {row['Category']}
Publisher: {row['Publisher']}
Description: {row['Description'][:300]}
----------------------------------------
"""
    return context

# -----------------------
# Gemini Response
# -----------------------
def generate_ai_response(user_input):
    context = search_books(user_input)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    You are a helpful AI Library Assistant.
    Based on this catalog:
    {context}

    Answer clearly:
    {user_input}
    """

    response = model.generate_content(
        prompt,
        generation_config={"max_output_tokens": 300}
    )

    return response.text

# -----------------------
# Streamlit UI
# -----------------------
st.set_page_config(page_title="AI Library Bot", layout="wide")

st.title("📚 AI Library Services Bot")

# -------- Chat Section --------
st.subheader("🔎 Ask About Books")

user_input = st.text_input("Enter your question")

if st.button("Search / Ask"):
    if user_input.strip() == "":
        st.warning("Please enter a query.")
    else:
        answer = generate_ai_response(user_input)
        st.success(answer)

# -------- LMS Section --------
st.subheader("📌 Library Services")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Place Hold (Book ID 1)"):
        lms.place_hold(1, 1)
        st.success("Hold placed successfully!")

with col2:
    if st.button("Renew Book (Book ID 1)"):
        lms.renew_book(1, 1)
        st.success("Book renewed!")

with col3:
    if st.button("Pay Fine"):
        lms.pay_fine(1)
        st.success("Fine cleared!")

# -------- Event Registration --------
st.subheader("🎟 Event Registration")

if st.button("Register for Event ID 1"):
    lms.register_event(1, 1)
    st.success("Registered for event!")

# -------- Analytics Dashboard --------
st.sidebar.title("📊 Admin Dashboard")

if st.sidebar.button("View Borrow Analytics"):
    conn = sqlite3.connect("library.db")
    data = pd.read_sql_query("SELECT * FROM borrowed", conn)
    conn.close()

    if not data.empty:
        st.sidebar.bar_chart(data["book_id"].value_counts())
    else:
        st.sidebar.info("No borrowing data yet.")

# -------- Feedback --------
st.subheader("⭐ Feedback")

rating = st.slider("Rate our chatbot", 1, 5)
comment = st.text_input("Any feedback?")

if st.button("Submit Feedback"):
    conn = sqlite3.connect("library.db")
    c = conn.cursor()
    c.execute("INSERT INTO feedback VALUES (?,?)",
              (rating, comment))
    conn.commit()
    conn.close()
    st.success("Thank you for your feedback!")