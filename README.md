# LangChain with Ollama (Free & Local Setup)

This repository documents my journey of learning **LangChain** using **local LLMs via Ollama**, without relying on paid APIs like OpenAI.

The goal is to understand LangChain fundamentals, modern APIs, and build GenAI applications in a **cost-free and production-relevant way**.

---

## 🚀 Motivation

Most LangChain tutorials use **OpenAI APIs**, which are paid.  
To avoid unnecessary costs while learning, I chose:

- **Ollama** → Run LLMs locally
- **LLaMA 3** → Open-source large language model
- **LangChain (latest modular setup)** → Industry-standard framework

This setup allows learning **100% of LangChain concepts** without spending money.

---

## 🧠 Tech Stack

- **Python 3.10+**
- **LangChain**
- **Ollama**
- **LLaMA 3**
- **Virtual Environment (venv)**
- **Windows OS**

---

---

## ⚙️ Setup Instructions

### 1️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```
2️⃣ Install Required Python Packages

```
pip install langchain langchain-core langchain-community
pip install langchain-ollama
```

3️⃣ Install Ollama (Local LLM Runtime)

Download and install Ollama from the official website:

👉 https://ollama.com/download

Verify installation:

```
ollama --version
```

4️⃣ Pull LLaMA 3 Model
ollama pull llama3


Verify model availability:
```
ollama list
```

You should see:
```
llama3
```
🧪 First Working LangChain + Ollama Example

``
📄test.py
``
```
from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="llama3")

response = llm.invoke("Explain LangChain in simple words")
print(response)

```
Run the script:
```
python test.py
```
## 📝 Notes & Learnings

**langchain_community.llms.Ollama** is deprecated

Use **langchain-ollama** and **OllamaLLM**

Ollama runs a local LLM server at http://localhost:11434

LangChain connects directly to this local backend

No API keys or paid services are required

## 🎯 What This Repository Covers

✅ Local LLM setup using Ollama

✅ LangChain + LLaMA 3 integration

✅ Latest LangChain modular syntax

✅ Free & offline GenAI development environment

## 🔜 Next Steps (Planned)

Prompt Templates & Runnables

Conversation Memory

RAG (PDF Chatbot)

Vector Databases (FAISS / Chroma)

FastAPI + LangChain backend

Dockerization

## 📌 Key Takeaway

LangChain is LLM-agnostic.
OpenAI is optional — local LLMs are powerful, private, and cost-free.

# 👨‍💻 Author

Bhushan Chaudhari
Backend Engineer | Python | Django | GenAI Enthusiast
