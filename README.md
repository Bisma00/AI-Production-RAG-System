# 🤖 Enterprise AI Production RAG System

A production-style Retrieval-Augmented Generation (RAG) system developed as part of the AI Engineering Internship Program.

This project demonstrates how modern enterprise AI assistants retrieve, rerank, validate, and generate responses from organizational knowledge sources using a scalable and modular architecture.

The system combines semantic search, keyword retrieval, reciprocal rank fusion (RRF), cross-encoder reranking, guardrails, evaluation frameworks, monitoring, FastAPI services, and Streamlit interfaces to deliver accurate and grounded responses.

---

## 🚀 Project Overview

Enterprise organizations generate large volumes of internal knowledge across HR policies, onboarding guides, technical documentation, compliance manuals, and operational workflows.

Traditional keyword search often fails to retrieve the most relevant information, resulting in poor user experience and reduced productivity.

This project addresses that challenge by building a production-ready RAG pipeline capable of:

- Understanding natural language queries
- Retrieving relevant information using hybrid search
- Improving relevance through reranking
- Generating context-aware responses using LLMs
- Providing source attribution for transparency
- Monitoring system performance and latency
- Enforcing safety through guardrails

The result is an enterprise-grade AI knowledge assistant capable of delivering accurate, explainable, and trustworthy answers.

---

## 🖥️ System Preview

### Streamlit Frontend

![Streamlit UI](screenshots/streamlit_ui.png)

The interactive frontend allows users to submit natural language queries and receive grounded responses with source attribution, latency metrics, and model information.

---

## 🎯 Key Objectives

- Build a modular production-style RAG architecture
- Implement document ingestion and preprocessing pipelines
- Generate semantic embeddings using transformer models
- Store and retrieve vectors using FAISS
- Combine semantic retrieval with BM25 keyword search
- Apply Reciprocal Rank Fusion (RRF) for hybrid retrieval
- Improve ranking using Cross-Encoder reranking
- Generate grounded responses using Large Language Models
- Implement query safety and guardrails
- Expose services through FastAPI APIs
- Create an interactive Streamlit frontend
- Evaluate system accuracy and latency
- Implement monitoring and performance logging

---

## ✨ Core Features

✅ Document Ingestion Pipeline

✅ Recursive Text Chunking

✅ Semantic Embeddings

✅ FAISS Vector Database

✅ BM25 Keyword Retrieval

✅ Hybrid Retrieval System

✅ Reciprocal Rank Fusion (RRF)

✅ Cross-Encoder Reranking

✅ Query Processing Pipeline

✅ OpenRouter LLM Integration

✅ Source Attribution

✅ Security Guardrails

✅ FastAPI Backend

✅ Streamlit Frontend

✅ Evaluation Framework

✅ Metrics Logging

✅ Health Monitoring Endpoint

✅ Docker Support

✅ Production-Ready Architecture

## 🏗️ System Architecture

The system follows a modular production-style Retrieval-Augmented Generation (RAG) architecture.

```text
User Query
     │
     ▼
Query Processing
     │
     ▼
Hybrid Retrieval
 ├── BM25 Retrieval
 └── Dense Retrieval (FAISS)
     │
     ▼
RRF Fusion
     │
     ▼
Cross Encoder Reranking
     │
     ▼
Top Context Selection
     │
     ▼
LLM Generation (OpenRouter)
     │
     ▼
Guardrails Validation
     │
     ▼
Response + Sources
```

---

## 📚 FastAPI Documentation

![Swagger Docs](screenshots/swagger_docs.png)

The backend exposes REST APIs through FastAPI with automatically generated Swagger documentation for testing and integration.

---

## 📂 Project Structure

```text
AI-Production-RAG-System/
│
├── app/
│   ├── api/
│   ├── retrieval/
│   ├── reranking/
│   ├── llm/
│   ├── guardrails/
│   ├── monitoring/
│   ├── evaluation/
│   ├── ingestion/
│   └── utils/
│
├── benchmark/
│
├── data/
│   ├── documents/
│   └── vector_store/
│
├── frontend/
│   └── streamlit_app.py
│
├── reports/
│   └── metrics.csv
│
├── scripts/
│
├── screenshots/
│
├── main.py
├── requirements.txt
├── Dockerfile
├── .env
└── README.md
```

---

## 🛠️ Technology Stack

### Backend

- FastAPI
- Uvicorn
- Python 3.11+

### Frontend

- Streamlit

### Retrieval

- FAISS
- Sentence Transformers
- BM25

### Reranking

- Cross Encoder
- MS MARCO MiniLM

### LLM Layer

- OpenRouter API
- GPT-3.5 Turbo

### Evaluation

- Custom Evaluation Framework
- Latency Tracking
- Grounding Validation

### Monitoring

- CSV Metrics Logging
- Health Endpoint

### Deployment

- Docker
- Environment Variables

---

## 🔍 Hybrid Retrieval Pipeline

The retrieval layer combines semantic and keyword-based retrieval techniques.

### 1. Dense Retrieval

Semantic embeddings are generated using:

```python
sentence-transformers/all-MiniLM-L6-v2
```

Embeddings are stored and searched using FAISS.

### 2. Sparse Retrieval

BM25 keyword retrieval enables lexical matching for exact terms and entity names.

### 3. Reciprocal Rank Fusion (RRF)

Results from both retrieval systems are merged using RRF.

Benefits:

- Better recall
- Improved retrieval diversity
- Reduced retrieval failures

---

## 🎯 Cross Encoder Reranking

Retrieved chunks are reranked using:

```python
cross-encoder/ms-marco-MiniLM-L-6-v2
```

Benefits:

- Improved relevance
- Better context quality
- Higher answer accuracy

---

## 🛡️ Security Guardrails

The system includes input-level protection mechanisms.

Features:

- Unsafe query detection
- Prompt injection prevention
- Restricted content filtering
- Query validation

Unsafe requests are blocked before reaching the retrieval or generation layers.

---

## 🤖 Response Generation

The final reranked context is provided to the LLM.

Current model:

```python
openai/gpt-3.5-turbo
```

The generated answer includes:

- Final response
- Source attribution
- Model information
- Latency statistics

---

## 🔄 API Workflow Demonstration

### Query Request

![API Request](screenshots/api_request.png)

### Generated Response

![API Response](screenshots/api_response.png)

The API receives user queries, retrieves relevant context, reranks documents, generates grounded responses, and returns source citations with latency information.

---

## 📊 Monitoring & Logging

Each query records:

- User query
- Model used
- Response latency

Metrics are stored in:

```text
reports/metrics.csv
```

This enables performance analysis and observability.

### Metrics Logging

![Metrics Logging](screenshots/metrics_logging.png)

---

## 🧪 Evaluation Results

The system is evaluated using predefined benchmark queries to measure:

- Accuracy
- Groundedness
- Retrieval Quality
- Average Latency

![Evaluation Report](screenshots/evaluation_report.png)

The evaluation framework ensures that generated answers remain factually grounded in retrieved documents.

---

## ❤️ Production Readiness

### Health Endpoint

![Health Endpoint](screenshots/health_endpoint.png)

The health endpoint enables monitoring systems and deployment platforms to verify service availability and operational status.

---

## 🎉 Conclusion

This project demonstrates the design and implementation of a production-style Retrieval-Augmented Generation (RAG) system capable of retrieving, validating, and generating grounded responses from enterprise knowledge sources.

By combining semantic retrieval, BM25 keyword search, Reciprocal Rank Fusion (RRF), Cross-Encoder reranking, security guardrails, evaluation frameworks, monitoring, FastAPI services, and an interactive Streamlit interface, the system provides accurate, explainable, and reliable answers while maintaining transparency through source attribution.

The project follows modular software engineering principles and production-oriented AI practices, making it scalable, maintainable, and suitable for real-world enterprise knowledge management scenarios.

This implementation serves as a practical example of how modern AI systems can bridge the gap between large language models and organizational knowledge to deliver trustworthy, efficient, and context-aware assistance.

---
