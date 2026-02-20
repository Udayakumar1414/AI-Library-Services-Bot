AI-Powered Library Assistant using RAG
Project Description:
The AI-Powered Library Assistant is an intelligent library management system built using Retrieval-Augmented Generation (RAG) that transforms large-scale book catalogs into a smart conversational assistant.

The system ingests up to 100,000+ real-world books, stores them in a vector database (FAISS), and uses semantic search to retrieve relevant titles. Gemini LLM then generates intelligent, human-like responses for book recommendations, summaries, availability status, and borrowing assistance.

This project demonstrates how AI can modernize traditional libraries by enabling smart search, automated book recommendations, conversational assistance, and digital catalog interaction — all built using free and open-source tools.

 Key Features:
 Large-Scale Book Catalog (100,000+ books supported)
 Semantic Search using Vector Embeddings
 Retrieval-Augmented Generation (RAG)
 Gemini LLM-powered responses
 Smart Book Recommendation Engine
 Book Hold & Renewal Simulation
 User Interaction Interface (Streamlit UI)
 Fast Vector Search with FAISS
 Secure API Key Handling using .env
 Fully Free & Student-Friendly Setup
 
 How It Works:
Book dataset (CSV format) is loaded.
Title + Description are converted into embeddings using Sentence Transformers.
Embeddings are stored in FAISS (Vector Database).
When a user searches:
 Query is converted to embedding
 Top relevant books are retrieved using semantic similarity
Retrieved results are passed to Gemini LLM
Gemini generates:
 Book recommendations
 Descriptions
 Reading suggestions
 Availability guidance
User can:
 Place Hold (by book title)
 Renew Book
 Ask general questions

System Architecture:
User Query
↓
Sentence Transformer (Embedding Model)
↓
FAISS Vector Search
↓
Relevant Book Context Retrieved
↓
Gemini LLM
↓
Smart Recommendation / Response

Technologies Used:
Python
Streamlit (Frontend UI)
Gemini LLM (google-generativeai)
FAISS (Vector Database)
Sentence Transformers
Pandas & NumPy
Retrieval-Augmented Generation (RAG)
dotenv (API Security)

What This Project Demonstrates:
Real-world RAG implementation
Vector database usage (FAISS)
Large-scale catalog handling
Gemini LLM integration
AI-driven recommendation systems
Practical AI system architecture
End-to-end ML application deployment

Use Cases:
University Digital Library
College Book Search System
Academic AI Assistant
Research Recommendation Engine
Smart Knowledge Base System

About:
Developed as a student AI project to demonstrate how Retrieval-Augmented Generation (RAG) and Gemini LLM can transform traditional library systems into intelligent, conversational AI-powered platforms.
