from typing import Any
import httpx


class ApiClientError(Exception):
    pass


class TimeManagerApiClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8000") -> None:
        self._base_url = base_url.rstrip("/")

    def create_log(self, task_name: str, category: str, duration_minutes: int, focus_score: int, notes: str = "") -> dict[str, Any]:
        payload = {"task_name": task_name, "category": category, "duration_minutes": duration_minutes, "focus_score": focus_score, "notes": notes}
        try:
            response = httpx.post(f"{self._base_url}/api/v1/logs", json=payload, timeout=5.0)
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError as exc:
            raise ApiClientError("Cannot reach FastAPI server. Make sure Uvicorn is running.") from exc
        except httpx.HTTPStatusError as exc:
            raise ApiClientError(f"Server rejected log ({exc.response.status_code}): {exc.response.text}") from exc


# ==============================================================================
# FILE EXPLANATION: client/api_client.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - This file is the network bridge between your Desktop App and FastAPI.
#    - Operation performed: CREATE a new Activity Log (task, category, duration,
#      focus score, notes) in SQLite via HTTP POST /api/v1/logs.
#    - It does NOT touch timetables, analytics, or update/delete existing tasks.
#    - Note: Date and timestamp (logged_at, date) are NOT sent from here;
#      your FastAPI Use Case (CreateActivityLogUseCase) generates them on the server.
#
# 2. FLOW POSITION:
#    [popup_window.py] --(calls create_log)--> [api_client.py] --(HTTP POST)--> [FastAPI logs_router.py]
#    [FastAPI] --(returns HTTP 201 + saved JSON with ID)--> [api_client.py] --(returns dict)--> [popup_window.py]
#
# 3. CLASS & METHOD BREAKDOWN:
#    - class ApiClientError:
#        Custom error raised whenever FastAPI is offline or rejects invalid data.
#        Lets the GUI show a clean error popup instead of crashing.
#    - class TimeManagerApiClient:
#        Holds the backend base URL and sends HTTP requests using httpx.
#    - def __init__(self, base_url):
#        Stores the server address (default http://127.0.0.1:8000) and strips any trailing "/".
#    - def create_log(self, task_name, category, duration_minutes, focus_score, notes):
#        Packs the 5 user inputs into a JSON payload, sends POST /api/v1/logs,
#        checks for 2xx success, and returns the newly saved log dictionary (including its DB id).
# ==============================================================================