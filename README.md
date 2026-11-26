# Week 4 Day 4 – Integrated AI Assistant

## 1. Project Overview

An Integrated AI Assistant developed using FastAPI, Retrieval-Augmented Generation (RAG), OpenRouter, ChromaDB, a Mock CRM API, and PostgreSQL.

The assistant can answer questions using uploaded documents, retrieve customer information from a CRM API, and retrieve customer order information from a PostgreSQL database.

## 2. Features

### 2.1 Document RAG
- Upload PDF and DOCX documents.
- Extract text from uploaded documents.
- Split extracted text into smaller chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document chunks using ChromaDB.
- Generate answers using retrieved document context.
- Maintain conversation history for chat sessions.

### 2.2 Mock CRM Integration
- Retrieve customer details using customer IDs.
- Support sample customer records.
- Handle missing customer records and API errors.
- Integrate CRM functionality with the AI assistant.

### 2.3 PostgreSQL Integration
- Connect the application to PostgreSQL using SQLAlchemy.
- Retrieve individual order information.
- Retrieve order history using customer IDs.
- Use parameterized SQL queries for database operations.

### 2.4 AI Tool Calling
- Use OpenRouter for LLM integration.
- Allow the LLM to select predefined tools.
- Retrieve CRM customer information.
- Retrieve customer order information.
- Present tool results in natural language.

### 2.5 Customer Order Access Checks
- Verify customer ownership before returning order details.
- Prevent unauthorized access to another customer's order.
- Require customer identification for order lookups.

**Security note:** A customer ID supplied in a chat request is not production-grade authentication. A production deployment should use verified login credentials or authentication tokens.

## 3. Technology Stack

- Python 3.12
- FastAPI
- OpenRouter
- ChromaDB
- Sentence Transformers
- PyMuPDF
- python-docx
- PostgreSQL
- SQLAlchemy
- Requests
- Pydantic
- Uvicorn

## 4. Project Structure

```text
Week4_Day4_Integrated_AI_Assistant/
│
├── app/
│   ├── db/
│   │   ├── __init__.py
│   │   └── database.py
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── chat.py
│   │   ├── documents.py
│   │   ├── mock_crm.py
│   │   ├── task1.py
│   │   ├── task2.py
│   │   └── task3.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ingestion.py
│   │   ├── llm.py
│   │   └── rag.py
│   │
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── crm.py
│   │   ├── orders.py
│   │   └── task4.py
│   │
│   ├── __init__.py
│   ├── main.py
│   └── models.py
│
├── data/
│   ├── chroma/       # Generated vector database (not committed)
│   └── uploads/      # Uploaded documents (not committed)
│
├── .env              # Local environment variables (not committed)
├── .gitignore
├── requirements.txt
├── test_crm.py
├── test_database.py
└── test_orders.py
```

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Week4_Day4_Integrated_AI_Assistant
```

### Step 2: Create a virtual environment

```bash
py -3.12 -m venv .venv
```

### Step 3: Activate the virtual environment

Windows CMD:

```cmd
.venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file in the project root.

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openrouter/free

UPLOAD_DIR=data/uploads
CHROMA_DIR=data/chroma

DATABASE_URL=postgresql+psycopg://YOUR_USERNAME:YOUR_PASSWORD@localhost:5432/assistant_db
```

Replace the example values with your own credentials and database configuration.

**Important:** Never upload your `.env` file, API keys, passwords, or private credentials to GitHub.

### Step 6: Configure PostgreSQL

- Create the PostgreSQL database.
- Configure the required order tables.
- Add sample customer orders and order items.
- Configure the database connection in `.env`.
- Use an appropriately restricted database account.

The database schema and sample data must match the SQL queries used by the application.

## 6. Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open the following URLs:

- Application: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- Swagger API documentation: http://127.0.0.1:8000/docs

## 7. Testing

Run the available test scripts:

```bash
python test_crm.py
python test_database.py
python test_orders.py
```

Compile the application files:

```bash
python -m compileall app
```

## 8. Security Considerations

- Store API keys and database credentials in environment variables.
- Exclude `.env` from GitHub.
- Use parameterized SQL queries.
- Restrict database permissions.
- Verify customer ownership before returning order information.
- Use predefined tools instead of allowing the LLM to execute arbitrary SQL.
- Use proper authentication before deploying the application in production.

## 9. Project Status

This project brings together document retrieval, CRM integration, database operations, and LLM-based tool calling in one FastAPI application.

The individual integrations should be configured and tested with valid API credentials and database records before deployment.

## 10. Reference

This project was developed as part of the Week 4 Day 4 Integrated AI Assistant assessment.

Implementation reference: https://github.com/sanjayrj-code/Week4_Day4_Integrated_AI_Assistant
