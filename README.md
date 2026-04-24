# 📄 Multi-File RAG Chatbot (LangChain + FastAPI + Streamlit)

An end-to-end **Retrieval-Augmented Generation (RAG)** system that allows users to upload multiple PDF documents and interact with them using natural language queries.

This project demonstrates how to build a **production-style AI application** by combining document processing, vector databases, and LLM-powered question answering.

---

## 🚀 Key Features

* 📂 Upload and process **multiple PDF files**
* ✂️ Intelligent **text chunking** for better retrieval
* 🔎 Semantic search using **vector embeddings (FAISS)**
* 🤖 LLM-powered answers using **Ollama (LLaMA3)**
* ⚡ FastAPI backend for scalable API design
* 🎨 Streamlit frontend for interactive UI
* 💾 Local vector storage for efficient querying

---

## 🧠 How It Works (Architecture Flow)

1. **Document Upload**

   * Users upload multiple PDFs via Streamlit UI

2. **Text Processing**

   * PDFs are loaded and split into smaller chunks using `RecursiveCharacterTextSplitter`

3. **Embedding Generation**

   * Each chunk is converted into vector embeddings using HuggingFace models

4. **Vector Storage**

   * Embeddings are stored in **FAISS vector database**

5. **Query Processing**

   * User question → converted into embedding
   * FAISS retrieves most relevant chunks

6. **Answer Generation**

   * Retrieved context + query → passed to LLM (LLaMA3)
   * Final response generated

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Frontend:** Streamlit
* **LLM:** Ollama (LLaMA3)
* **Framework:** LangChain
* **Vector DB:** FAISS
* **Embeddings:** HuggingFace Transformers
* **Language:** Python

---

## 📁 Project Structure

```
multi-file-rag/
│
├── main.py              # FastAPI backend
├── app.py               # Streamlit frontend
├── requirements.txt     # Dependencies
├── README.md
├── .gitignore
├── .env.example
│
├── docs/                # Uploaded PDFs (ignored)
├── vectorstore/         # FAISS storage (ignored)
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-username/multi-file-rag.git
cd multi-file-rag
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Ollama (LLM)

```bash
ollama run llama3
```

### 4. Start Backend (FastAPI)

```bash
uvicorn main:app --reload
```

### 5. Start Frontend (Streamlit)

```bash
streamlit run app.py
```

---

## 💡 Usage

* Upload one or more PDF files
* Click **Upload & Process**
* Ask questions related to the documents
* Get AI-generated contextual answers

---

## 🔐 Environment Variables

If using APIs (optional), create a `.env` file:

```
OPENAI_API_KEY=your_key_here
HUGGINGFACE_API_KEY=your_key_here
```

⚠️ Do NOT upload `.env` to GitHub
Use `.env.example` for reference

---

## 📌 Future Improvements

* Chat history memory (context-aware conversations)
* Streaming responses (real-time output)
* Multi-format support (PDF, DOCX, TXT)
* Cloud deployment (Render / AWS)
* Authentication system
* UI enhancements (charts, highlights)

---

## 🎯 Use Cases

* 📚 Academic research assistant
* 📊 Business document analysis
* 📑 Legal/financial document Q&A
* 🧑‍💻 Personal knowledge base chatbot

---

## 👩‍💻 Author

**Vaishnavi Reddy**
AI/ML Engineer | Data Science Enthusiast

---

## ⭐ Why This Project Matters

This project showcases:

* Real-world **LLM application development**
* Understanding of **RAG architecture**
* Backend + frontend integration
* Scalable AI system design

It is highly relevant for roles in:

* AI/ML Engineering
* Data Science
* Generative AI Development

---
