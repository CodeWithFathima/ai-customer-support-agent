# AI Customer Support Agent

An AI-powered customer support application that uses Retrieval-Augmented Generation (RAG) to answer customer questions based on a predefined knowledge base.

## Features

- Retrieval-Augmented Generation (RAG)
- Semantic search using Sentence Transformers
- FAISS vector database for similarity search
- FastAPI backend for handling questions
- Groq LLM for generating responses
- Streamlit chat interface
- Context-based answers to reduce unsupported responses
- Fallback response when relevant information is unavailable

## Technologies Used

- **Programming Language:** Python
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Embeddings:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **Vector Store:** FAISS
- **LLM:** Groq (`openai/gpt-oss-20b`)
- **Libraries:** NumPy, Requests

## Project Workflow

1. Load customer support documents.
2. Split documents into smaller chunks.
3. Convert text chunks into embeddings.
4. Store embeddings in FAISS.
5. Retrieve relevant chunks for a customer question.
6. Send the retrieved context to the LLM.
7. Generate an answer based on the available information.

## Project Structure

```text
AI-Customer-Support-Agent/
│
├── app/
│   ├── main.py
│   └── rag/
│       ├── __init__.py
│       ├── chunker.py
│       ├── embeddings.py
│       ├── evaluation.py
│       ├── evaluation_practice.py
│       ├── generation.py
│       ├── retriever.py
│       ├── test_generation.py
│       └── vector_store.py
│
├── documents/
├── experiments/
├── screenshots/
├── streamlit_app.py
├── requirements.txt
└── README.md
```
## Application Screenshot

![AI Customer Support Agent Chat Interface](screenshots/chat-interface.png)
![Chat Interface](screenshots/chat-interface.png)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/CodeWithFathima/ai-customer-support-agent.git
cd ai-customer-support-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

## Run the Application

### Start the FastAPI backend

```bash
uvicorn app.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Streamlit frontend

Open another terminal and run:

```bash
streamlit run streamlit_app.py
```

## Evaluation

The RAG retrieval system was evaluated using a small custom question set.

At the selected distance threshold of 1.20:

- **Macro Precision:** 0.75
- **Macro Recall:** 1.00
- **Macro F1-score:** 0.83

These results are from a small project-level evaluation and are not a production performance guarantee.

## Future Improvements

- Expand the customer support knowledge base.
- Improve retrieval accuracy.
- Add more evaluation questions.
- Deploy the application online.

## Author

Fathima

[GitHub Repository](https://github.com/CodeWithFathima/ai-customer-support-agent)
