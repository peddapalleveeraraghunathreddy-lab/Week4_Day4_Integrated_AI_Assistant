# Week 4 Day 4 – Integrated AI Assistant

## 1. Project Overview

An Integrated AI Assistant developed using FastAPI, Retrieval-Augmented Generation (RAG), OpenRouter, ChromaDB, a Mock CRM API, and PostgreSQL.

The application allows users to:
- Upload PDF and DOCX documents.
- Ask questions using document-based RAG.
- Retrieve customer information from a Mock CRM API.
- Retrieve customer order information from PostgreSQL.
- Generate formal and friendly email drafts.
- Interact with the assistant through a web-based frontend.

## 2. Features

### 2.1 Task 1 – Document Upload and RAG Ingestion
- Upload PDF and DOCX documents.
- Extract text from uploaded documents.
- Split extracted text into smaller chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document chunks using ChromaDB.

### 2.2 Task 2 – RAG Chat Assistant
- Answer questions using retrieved document context.
- Integrate OpenRouter for LLM responses.
- Maintain conversation history using session IDs.
- Return relevant document sources.
- Support AI tool calling for CRM and order-related queries.

### 2.3 Task 3 – Mock CRM Integration
- Retrieve customer details using customer IDs.
- Support sample customer records.
- Handle missing customer records and API errors.
- Integrate CRM functionality with the AI assistant.

### 2.4 Task 4 – PostgreSQL Order Integration
- Connect PostgreSQL using SQLAlchemy.
- Retrieve individual order information.
- Retrieve customer order history.
- Use parameterized SQL queries.
- Verify customer ownership before returning order information.

### 2.5 Task 5 – AI Email Drafting
- Generate email drafts using OpenRouter.
- Support formal and friendly tones.
- Use the conversation history to prepare email content.
- Generate an email subject and body.
- Draft emails without automatically sending them.

### 2.6 Task 6 – Web Frontend
- HTML, CSS and JavaScript-based interface.
- Upload PDF and DOCX documents.
- Chat with the AI assistant.
- Display generated answers and document sources.
- Generate email drafts.
- Connect the frontend to FastAPI using HTTP requests and CORS.

### 2.7 Task 7 – Testing
- Unit testing for CRM and PostgreSQL order tools.
- End-to-end testing of application functionality.
- Mock external service responses during unit tests.
- Save end-to-end test results in CSV format.

**Test results:**
- Unit tests: 8/8 passed.
- End-to-end tests: 10/10 passed.
- Total: 18/18 tests passed.

### 2.8 Task 8 – Architecture Documentation
- Document application architecture.
- Explain component responsibilities.
- Describe application data flow.
- Include an architecture diagram.
- Document security considerations.

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.12 |
| Backend | FastAPI, Uvicorn |
| Frontend | HTML, CSS, JavaScript |
| LLM Integration | OpenRouter |
| RAG | ChromaDB |
| Embeddings | Sentence Transformers |
| Document Processing | PyMuPDF, python-docx |
| Database | PostgreSQL |
| Database ORM | SQLAlchemy |
| HTTP Requests | Requests |
| Validation | Pydantic |
| Testing | unittest, unittest.mock |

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
│   │   ├── task3.py
│   │   └── task5.py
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
├── frontend/
│   └── task6_frontend.html
│
├── tests/
│   ├── task7_unit_tests.py
│   ├── task7_end_to_end_tests.py
│   └── task7_test_results.csv
│
├── docs/
│   └── task8_architecture.md
│
├── data/
│   ├── chroma/       # Generated vector database
│   └── uploads/     # Uploaded documents
│
├── .env              # Local environment variables
├── .gitignore
├── requirements.txt
├── README.md
├── test_crm.py
├── test_database.py
└── test_orders.py
```

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/peddapalleveeraraghunathreddy-lab/Week4_Day4_Integrated_AI_Assistant.git

cd Week4_Day4_Integrated_AI_Assistant
```

### Step 2: Create a virtual environment

```bash
py -3.12 -m venv .venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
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

**Security:** Never upload `.env`, API keys, passwords, or private credentials to GitHub.

### Step 6: Configure PostgreSQL

- Create the PostgreSQL database.
- Configure the required order tables.
- Add sample customer orders and order items.
- Configure the database connection in `.env`.
- Use an appropriately restricted database account.

The database schema and sample data must match the SQL queries used by the application.

## 6. Run the Application

### Step 1: Start the FastAPI backend

```bash
uvicorn app.main:app --reload
```

Backend URLs:

- Application: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- Swagger documentation: http://127.0.0.1:8000/docs

### Step 2: Start the frontend

Open a second terminal and run:

```bash
python -m http.server 5500
```

Open the frontend:

http://127.0.0.1:5500/frontend/task6_frontend.html

Keep both backend and frontend servers running while using the application.

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/documents` | Upload a document |
| GET | `/documents` | List uploaded documents |
| POST | `/chat` | Chat with the AI assistant |
| GET | `/customers/{customer_id}` | Retrieve customer details |
| POST | `/draft-email` | Generate an email draft |
| GET | `/health` | Check backend health |

Refer to Swagger documentation at `/docs` for request and response schemas.

## 8. Testing

### Unit tests

Run:

```bash
python -m unittest tests.task7_unit_tests -v
```

**Verified result: 8/8 tests passed.**

### End-to-end tests

First, start the FastAPI backend. Then run:

```bash
python tests/task7_end_to_end_tests.py
```

The test script checks document questions, CRM queries, order queries, and email drafting.

Results are saved in:

`tests/task7_test_results.csv`

**Verified result: 10/10 tests passed.**

### Overall testing summary

| Test Type | Passed | Failed |
|---|---:|---:|
| Unit Tests | 8 | 0 |
| End-to-End Tests | 10 | 0 |
| **Total** | **18** | **0** |

These are the results from the completed test runs. The end-to-end tests require the backend and configured external services to be available.

## 9. Security Considerations

- Store API keys and database credentials in environment variables.
- Exclude `.env` from GitHub.
- Use parameterized SQL queries.
- Restrict database permissions.
- Verify customer ownership before returning order information.
- Use predefined tools instead of allowing the LLM to execute arbitrary SQL.
- Configure proper authentication before production deployment.

**Note:** A customer ID supplied in a chat request is not production-grade authentication. A production deployment should use verified login credentials or authentication tokens.

## 10. Architecture

The application follows this high-level flow:

```mermaid
flowchart TD
    U[User] --> F[Frontend]
    F --> API[FastAPI Backend]

    API --> T1[Document Ingestion]
    API --> T2[RAG Chat]
    API --> T3[CRM Integration]
    API --> T4[PostgreSQL Order Tools]
    API --> T5[Email Drafting]

    T1 --> C[ChromaDB]
    T2 --> C
    T2 --> L[OpenRouter LLM]
    T3 --> CRM[Mock CRM API]
    T4 --> DB[PostgreSQL]
    T5 --> L

    L --> API
    CRM --> API
    DB --> API
    API --> F
```

For detailed architecture and data flow, see:

`docs/task8_architecture.md`

## 11. Project Status

**Week 4 Day 4 – Integrated AI Assistant: Tasks 1–8 completed.**

- Document ingestion and RAG.
- LLM integration and tool calling.
- CRM and PostgreSQL integration.
- AI email drafting.
- Web frontend.
- Unit and end-to-end testing.
- Architecture documentation.

## 12. Repository

GitHub repository:

https://github.com/peddapalleveeraraghunathreddy-lab/Week4_Day4_Integrated_AI_Assistant



Developed as part of the Week 4 Day 4 Integrated AI Assistant assessment.
