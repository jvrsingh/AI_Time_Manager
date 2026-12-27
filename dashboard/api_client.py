from typing import Any
import httpx


class DashboardApiError(Exception):
    pass


class DashboardApiClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8000") -> None:
        self._base_url = base_url.rstrip("/")

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        try:
            response = httpx.get(f"{self._base_url}{path}", params=params, timeout=5.0)
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError as exc:
            raise DashboardApiError("Cannot connect to FastAPI. Make sure Uvicorn is running on port 8000.") from exc
        except httpx.HTTPStatusError as exc:
            raise DashboardApiError(f"API error ({exc.response.status_code}): {exc.response.text}") from exc

    def get_summary(self, start_date: str | None = None, end_date: str | None = None) -> dict[str, Any]:
        params = {k: v for k, v in {"start_date": start_date, "end_date": end_date}.items() if v is not None}
        return self._get("/api/v1/analytics/summary", params=params)

    def get_logs(self, start_date: str | None = None, end_date: str | None = None) -> list[dict[str, Any]]:
        params = {k: v for k, v in {"start_date": start_date, "end_date": end_date}.items() if v is not None}
        return self._get("/api/v1/logs", params=params)

    def get_timetable(self) -> list[dict[str, Any]]:
        return self._get("/api/v1/timetable")


    def _post(self, path: str, payload: dict[str, Any], timeout: float = 30.0) -> Any:
        try:
            response = httpx.post(f"{self._base_url}{path}", json=payload, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError as exc:
            raise DashboardApiError("Cannot connect to FastAPI. Make sure Uvicorn is running on port 8000.") from exc
        except httpx.HTTPStatusError as exc:
            raise DashboardApiError(f"API error ({exc.response.status_code}): {exc.response.text}") from exc

    def get_ai_coach_report(self, start_date: str | None = None, end_date: str | None = None, user_question: str = "") -> dict[str, Any]:
        payload = {"start_date": start_date, "end_date": end_date, "user_question": user_question}
        return self._post("/api/v1/ai/coach", payload=payload, timeout=30.0)


# ==============================================================================
# FILE EXPLANATION: dashboard/api_client.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - Network adapter for the Streamlit Dashboard.
#    - Operation performed: READ-ONLY HTTP GET calls to fetch analytics summary,
#      activity logs, and timetable entries from your FastAPI backend.
#    - Does NOT access SQLite directly—Streamlit talks ONLY to FastAPI.
#
# 2. FLOW POSITION:
#    [dashboard/app.py] --(calls get_summary/get_logs/get_timetable)--> [dashboard/api_client.py]
#      --(HTTP GET via httpx)--> [FastAPI Routers] --(JSON)--> [dashboard/app.py]
#
# 3. CLASS & METHOD BREAKDOWN:
#    - class DashboardApiError:
#        Custom exception so the dashboard can show a clean red alert banner if Uvicorn is off.
#    - class DashboardApiClient:
#        Centralizes all backend HTTP calls using one shared base_url.
#    - def _get(self, path, params):
#        Private reusable helper that executes httpx.get, checks for 2xx status, and parses JSON.
#    - def get_summary / get_logs / get_timetable:
#        Public methods that build optional date query params and call _get() for each endpoint.
# ==============================================================================


#    - def _post(self, path, payload, timeout):
#        Private helper for HTTP POST requests with a 30s timeout for LLM responses.
#    - def get_ai_coach_report(self, start_date, end_date, user_question):
#        Sends the selected date range and question to POST /api/v1/ai/coach and returns the coaching JSON.