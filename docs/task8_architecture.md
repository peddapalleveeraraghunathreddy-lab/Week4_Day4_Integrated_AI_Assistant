
# Integrated AI Assistant – Architecture Documentation

## 1. System Architecture

The Integrated AI Assistant uses a FastAPI backend connected to a frontend, document retrieval system, Mock CRM API, PostgreSQL database, and OpenRouter LLM.

### Architecture Diagram

```mermaid
flowchart TD
    U[User] --> UI[Frontend HTML CSS JavaScript]

    UI --> API[FastAPI Backend]

    API --> T1[Task 1 - Document Upload]
    API --> T2[Task 2 - RAG Chat]
    API --> T3[Task 3 - CRM Integration]
    API --> T4[Task 4 - PostgreSQL Order Tools]
    API --> T5[Task 5 - Email Drafting]

    T1 --> PDF[PDF and DOCX Extraction]
    PDF --> CH[ChromaDB Vector Store]

    T2 --> CH
    T2 --> LLM[OpenRouter LLM]

    T3 --> CRM[Mock CRM API]

    T4 --> DB[PostgreSQL Database]

    T5 --> LLM

    LLM --> API
    CRM --> API
    DB --> API

    API --> UI
    UI --> U
```

## 2. Component Description

| Component | Responsibility |
|---|---|
| Frontend | User interface for document upload, chat and email drafting |
| FastAPI | Handles API requests and application routing |
| Task 1 | Extracts and stores uploaded documents |
| Task 2 | Retrieves relevant document chunks and generates answers |
| Task 3 | Retrieves customer details from Mock CRM |
| Task 4 | Retrieves order information from PostgreSQL |
| Task 5 | Generates formal and friendly email drafts |
| ChromaDB | Stores document embeddings |
| OpenRouter | Provides LLM responses |
| PostgreSQL | Stores customer order information |

## 3. Data Flow

1. User interacts with the frontend.
2. Frontend sends requests to FastAPI.
3. FastAPI routes requests to the appropriate task.
4. Document questions use ChromaDB retrieval and the LLM.
5. CRM questions use the Mock CRM API.
6. Order questions use PostgreSQL tools.
7. Email requests use the LLM to generate drafts.
8. FastAPI returns results to the frontend.

## 4. Technologies Used

- Python
- FastAPI
- HTML, CSS and JavaScript
- ChromaDB
- OpenRouter API
- PostgreSQL
- SQLAlchemy
- Pydantic
- Requests

## 5. Security Considerations

- API keys are stored in environment variables.
- Database credentials are stored in the `.env` file.
- `.env` is excluded from Git using `.gitignore`.
- Customer order access is checked against the supplied customer ID.
- Email drafts are generated but are not automatically sent.

## 6. Conclusion

The Integrated AI Assistant combines document-based question answering, CRM integration, order information retrieval and email drafting into one application.

The FastAPI backend connects the frontend with the different services and returns responses to the user.
```

### Step 3: Save

Press `Ctrl + S`.

<badge color="success">Task 8 documentation created</badge>

### Step 4: Confirm your project structure

Your project should now contain:

```text
week4_Day4_AI_Assistant/
│
├── app/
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
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

Tell me when you have pasted and saved the architecture documentation. Then we'll review your README and GitHub submission.