from fastapi import APIRouter, Depends, Query
from time_manager.api.dependencies import get_analytics_summary_use_case
from time_manager.api.schemas.analytics_schema import AnalyticsSummaryResponse
from time_manager.application.analytics import GetAnalyticsSummaryUseCase

router = APIRouter(prefix="/api/v1/analytics", tags=["Analytics"])


@router.get("/summary", response_model=AnalyticsSummaryResponse)
def get_analytics_summary(start_date: str | None = Query(default=None, pattern=r"^\d{4}-\d{2}-\d{2}$"), end_date: str | None = Query(default=None, pattern=r"^\d{4}-\d{2}-\d{2}$"), use_case: GetAnalyticsSummaryUseCase = Depends(get_analytics_summary_use_case)):
    return use_case.execute(start_date=start_date, end_date=end_date)


# ==============================================================================
# FILE EXPLANATION: api/v1/analytics_router.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - Exposes the Analytics Engine over HTTP at GET /api/v1/analytics/summary.
#    - Operation performed: Accepts optional start_date and end_date query params
#      (YYYY-MM-DD), triggers GetAnalyticsSummaryUseCase, and returns JSON metrics.
#
# 2. FLOW POSITION:
#    [Client / Streamlit] --(GET /api/v1/analytics/summary)--> [analytics_router.py]
#      --(Depends)--> [dependencies.py] --> [GetAnalyticsSummaryUseCase] --> JSON response
#
# 3. FUNCTION BREAKDOWN:
#    - def get_analytics_summary(start_date, end_date, use_case):
#        Validates optional ISO date query parameters and delegates all math to
#        GetAnalyticsSummaryUseCase.execute().
# ==============================================================================