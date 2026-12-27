from pydantic import BaseModel, ConfigDict


class CategoryBreakdownResponse(BaseModel):
    category: str
    total_minutes: int
    percentage: float

    model_config = ConfigDict(from_attributes=True)


class AnalyticsSummaryResponse(BaseModel):
    total_logs: int
    total_minutes: int
    average_focus_score: float
    planned_daily_minutes: int
    category_breakdown: list[CategoryBreakdownResponse]

    model_config = ConfigDict(from_attributes=True)


# ==============================================================================
# FILE EXPLANATION: api/schemas/analytics_schema.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - Defines the exact JSON response contract for GET /api/v1/analytics/summary.
#    - Operation supported: Serializing pure domain dataclasses (AnalyticsSummary
#      and CategoryBreakdown) into validated HTTP JSON.
#
# 2. FLOW POSITION:
#    [analytics_router.py] --(returns AnalyticsSummary entity)--> [FastAPI + AnalyticsSummaryResponse]
#      --> JSON sent to Swagger / Postman / Streamlit Dashboard
#
# 3. CLASS BREAKDOWN:
#    - class CategoryBreakdownResponse:
#        JSON DTO for one category row (category, total_minutes, percentage).
#    - class AnalyticsSummaryResponse:
#        Top-level JSON DTO containing nested list[CategoryBreakdownResponse].
# ==============================================================================