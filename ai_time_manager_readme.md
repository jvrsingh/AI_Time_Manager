# Personal AI Time Manager (`AI_Time_Manager`)

A modular, local-first personal productivity tracker, analytics engine, and cloud-LLM coaching assistant built with **Python 3.12**, **FastAPI**, **SQLAlchemy 2.0**, **SQLite**, **Streamlit**, and **Google Gemini** following **Hexagonal Architecture (Ports & Adapters)**.

> **Project Status:** Completed MVP prototype (**Phases 1–4.3**). Next-generation V1 development (goals, safe voice/text command center, TTS, hybrid RAG, LangGraph agent, and MCP) continues in the fresh **`AI_Coach`** repository.

---

## Key Features Implemented

* **Hexagonal Architecture (Ports & Adapters):** Pure Python `@dataclass` domain entities and `Protocol` ports isolated from FastAPI, SQLAlchemy, and Gemini SDKs, using role-based file naming (`*_entity.py`, `*_model.py`, `*_schema.py`, `*_router.py`).
* **Activity Logging & Timetable CRUD:** Versioned REST endpoints backed by SQLAlchemy 2.0 and SQLite with Pydantic v2 validation and per-request session dependency injection.
* **Desktop Check-In Client:** Lightweight, HTTP-only Tkinter pop-up timer (`client/tracker.py`) with configurable intervals, focus scoring (1–5), and snooze support.
* **Analytics Engine & Streamlit Dashboard:** Backend summary metrics (`GET /api/v1/analytics/summary`) powering an interactive local web dashboard (`dashboard/app.py`) with KPI cards, category bar charts, activity/timetable tables, and date-range filters.
* **Swappable Cloud AI Coach (Gemini):** `LLMProvider` port with a `GeminiLLMClient` adapter (`google-genai`, `gemini-3.5-flash-lite`) featuring structured JSON output, empty-log quota protection, and automatic retry backoff for transient `503`/`429` spikes, wired into the dashboard's **Ask My AI Coach** panel.

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Language** | Python 3.12 |
| **API & Validation** | FastAPI, Uvicorn, Pydantic v2, `pydantic-settings` |
| **Persistence** | SQLAlchemy 2.0, SQLite |
| **LLM Integration** | Google Gemini (`google-genai` SDK, `gemini-3.5-flash-lite`) |
| **Frontend & Client** | Streamlit (`dashboard/`), Tkinter + `httpx` (`client/`) |

---

## Project Structure

```text
AI_Time_Manager/
├── .env.example                    # Safe environment variable template
├── pyproject.toml                  # Editable package configuration
├── requirements.txt                # Pinned dependencies
├── client/                         # HTTP-only Tkinter desktop check-in client
│   ├── api_client.py
│   ├── popup_window.py
│   └── tracker.py
├── dashboard/                      # HTTP-only Streamlit web dashboard
│   ├── api_client.py
│   └── app.py
└── src/time_manager/
    ├── main.py                     # FastAPI app, lifespan init_db(), router wiring
    ├── core/
    │   └── config.py               # Pydantic Settings (.env loader)
    ├── domain/                     # Pure Python (zero framework imports)
    │   ├── entities/               # ActivityLog, TimetableEntry, AnalyticsSummary, CoachReport
    │   └── ports/                  # LogRepository, TimetableRepository, LLMProvider
    ├── application/                # Business use cases & services
    │   ├── logs/
    │   ├── timetable/
    │   ├── analytics/
    │   └── ai/                     # AiCoachService
    ├── infrastructure/             # Swappable external adapters
    │   ├── db/                     # SQLAlchemy session, ORM models, repositories
    │   └── llm/                    # GeminiLLMClient
    └── api/                        # HTTP delivery layer
        ├── dependencies.py         # FastAPI Depends() wiring
        ├── schemas/                # Pydantic request/response DTOs
        └── v1/                     # Versioned routers
```

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Application liveness check |
| `POST` | `/api/v1/logs` | Create a new activity log |
| `GET` | `/api/v1/logs` | List activity logs (optional `start_date`, `end_date` ISO filters) |
| `POST` | `/api/v1/timetable` | Create a planned timetable entry |
| `GET` | `/api/v1/timetable` | List timetable entries (optional `day_of_week` filter) |
| `PUT` | `/api/v1/timetable/{item_id}` | Update a timetable entry |
| `DELETE` | `/api/v1/timetable/{item_id}` | Delete a timetable entry |
| `GET` | `/api/v1/analytics/summary` | Get KPIs and category breakdown for a date range |
| `POST` | `/api/v1/ai/coach` | Generate a grounded AI coaching report (`summary`, `wins`, `gaps`, `action_plan`) |

Interactive OpenAPI / Swagger documentation is available at `http://127.0.0.1:8000/docs`.

---

## Quick Start (Windows PowerShell)

### 1. Setup Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` and add your Gemini API key from Google AI Studio:
```env
APP_NAME=Personal AI Time Manager
API_HOST=127.0.0.1
API_PORT=8000
DATABASE_PATH=time_manager.db
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

### 3. Run the Application
* **Terminal 1 — FastAPI Backend:**
  ```powershell
  uvicorn time_manager.main:app --reload
  ```
* **Terminal 2 — Streamlit Dashboard (`http://localhost:8501`):**
  ```powershell
  python -m streamlit run dashboard\app.py
  ```
* **Terminal 3 (Optional) — Desktop Check-In Timer:**
  ```powershell
  python -m client.tracker
  ```

---

## Delivery Summary

* **Phase 1:** Workspace setup, Hexagonal layout, SQLAlchemy 2.0 + SQLite bootstrap, `/health`
* **Phase 2:** Activity Logs API, Timetable CRUD API, and Tkinter HTTP desktop client
* **Phase 3:** Analytics Summary API and Streamlit visual dashboard
* **Phase 4 (4.1–4.3):** Swappable `LLMProvider` port, `GeminiLLMClient` adapter with retry logic, `POST /api/v1/ai/coach`, and Streamlit AI Coach panel