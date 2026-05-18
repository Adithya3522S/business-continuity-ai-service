# Business Continuity Planner AI Service

**AI-Powered Business Continuity Planning Platform**  
_Intelligent incident analysis, recovery recommendations, and automated continuity report generation using LLMs, RAG, and semantic search._

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-00A3FF?style=for-the-badge&logo=groq&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F00?style=for-the-badge&logo=chromadb&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

---

## ✨ Features

- AI-Powered Incident Analysis using Groq LLMs
- Intelligent Recovery Recommendations
- Automated Business Continuity Report Generation
- RAG (Retrieval-Augmented Generation) Pipeline
- Semantic Similarity Search with ChromaDB
- Historical Incident Memory Retrieval
- Structured JSON API Responses
- Interactive Swagger Documentation
- Input Sanitization & Rate Limiting
- Docker Support
- Automated Testing with Pytest

---

## 🛠 Tech Stack

### Backend

- Python 3.10+
- Flask + Flask-CORS + Flasgger (Swagger UI)

### AI & ML

- Groq LLM API
- Sentence Transformers (`all-MiniLM-L6-v2`)
- ChromaDB Vector Database

### DevOps & Testing

- Docker & Docker Compose
- Pytest
- Logging

---

## 🧠 AI Architecture

```mermaid
flowchart TD
    A[User Incident] --> B[Embedding Generation]
    B --> C[ChromaDB Semantic Search]
    C --> D[Retrieve Similar Incidents]
    D --> E[Context Injection into Prompt]
    E --> F[Groq LLM Processing]
    F --> G[AI Recommendations & Reports]
```
---

## 📁 Project Structure

```text
business-continuity-ai-service/
│
├── app.py
├── requirements.txt
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
│
├── middleware/
│   ├── sanitiser.py
│   └── rate_limit.py
│
├── prompts/
│   ├── describe_prompt.txt
│   ├── recommend_prompt.txt
│   └── report_prompt.txt
│
├── routes/
│   ├── describe.py
│   ├── recommend.py
│   ├── report.py
│   ├── memory.py
│   └── health.py
│
├── services/
│   ├── groq_client.py
│   ├── chroma_service.py
│   ├── cache_service.py
│   └── logger_service.py
│
├── tests/
│   ├── __init__.py
│   └── test_app.py
│
├── logs/
├── chroma_data/
└── README.md
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/describe` | Analyze and describe incident |
| POST | `/recommend` | Generate recovery recommendations |
| POST | `/generate-report` | Generate continuity report |
| POST | `/memory/search` | Search similar incidents |

Interactive Swagger UI:

```text
http://localhost:5000/apidocs
```

---

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone <https://github.com/Adithya3522S/business-continuity-ai-service>
cd business-continuity-ai-service
```

---

### 2. Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create `.env` file:

```env
GROQ_API_KEY=gsk_your_api_key_here
ANONYMIZED_TELEMETRY=False
```

---

### 5. Run Application

```bash
python app.py
```

Application runs at:

```text
http://localhost:5000
```

---

## 📸 Swagger Documentation

Open:

```text
http://localhost:5000/apidocs
```

for interactive API testing.

---

## 📌 Example API Request

### POST `/recommend`

#### Request

```json
{
  "incident": "Flood damaged primary servers"
}
```

#### Response

```json
{
  "generated_at": "2026-05-18T15:52:24.048010",
  "current_incident": "Flood damaged primary servers",
  "similar_incidents": [
    "Flood caused server room outage"
  ],
  "recommendations": [
    {
      "action_type": "Relocation of Server Room",
      "description": "Move the server room to a flood-proof location",
      "priority": "HIGH"
    }
  ]
}
```

---

## 🧪 Running Tests

```bash
pytest
```

Expected result:

```text
5 passed
```

---

## 🐳 Docker Support

### Build Docker Image

```bash
docker build -t bc-ai-service .
```

### Run Docker Container

```bash
docker run -p 5000:5000 --env-file .env bc-ai-service
```

---

## 🔐 Security Features

- Input sanitization
- Prompt injection protection
- Rate limiting
- Structured JSON validation

---

## 📊 Logging

Application logs are stored in:

```text
logs/app.log
```

---

## 🔮 Future Enhancements

- Redis caching
- LangChain integration
- Authentication system
- Real-time monitoring dashboard
- CI/CD pipeline
- Kubernetes deployment

---

## 👨‍💻 Author

**Adithya K Lapoji**  
AI Engineer — Business Continuity Planner Project
