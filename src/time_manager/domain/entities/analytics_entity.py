from dataclasses import dataclass


@dataclass
class CategoryBreakdown:
    category: str
    total_minutes: int
    percentage: float


@dataclass
class AnalyticsSummary:
    total_logs: int
    total_minutes: int
    average_focus_score: float
    planned_daily_minutes: int
    category_breakdown: list[CategoryBreakdown]


# ==============================================================================
# FILE EXPLANATION: domain/entities/analytics_entity.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - Defines the pure Python data structures for productivity analytics.
#    - Operation supported: Holding calculated metrics (total logs, total time,
#      average focus score, planned daily minutes, and per-category breakdown).
#    - Does NOT touch SQLite or FastAPI; it is a pure domain output model.
#
# 2. FLOW POSITION:
#    [get_summary.py (Use Case)] --(creates & returns)--> [AnalyticsSummary]
#      --> [analytics_router.py] --(converts via analytics_schema.py)--> JSON response
#
# 3. CLASS BREAKDOWN:
#    - class CategoryBreakdown:
#        Represents one category's share (e.g., Project: 90 min, 100.0%).
#    - class AnalyticsSummary:
#        Holds the complete summary report including a list of CategoryBreakdown items.
# ==============================================================================