from time_manager.domain.entities import AnalyticsSummary, CategoryBreakdown
from time_manager.domain.ports import LogRepository, TimetableRepository


class GetAnalyticsSummaryUseCase:
    def __init__(self, log_repo: LogRepository, timetable_repo: TimetableRepository) -> None:
        self._log_repo = log_repo
        self._timetable_repo = timetable_repo

    def execute(self, start_date: str | None = None, end_date: str | None = None) -> AnalyticsSummary:
        logs = self._log_repo.list_by_date_range(start_date=start_date, end_date=end_date)
        timetable_entries = self._timetable_repo.list_all(day_of_week="Daily")
        planned_daily_minutes = sum(entry.planned_minutes for entry in timetable_entries)

        total_logs = len(logs)
        if total_logs == 0:
            return AnalyticsSummary(total_logs=0, total_minutes=0, average_focus_score=0.0, planned_daily_minutes=planned_daily_minutes, category_breakdown=[])

        total_minutes = sum(log.duration_minutes for log in logs)
        average_focus = round(sum(log.focus_score for log in logs) / total_logs, 2)

        category_totals: dict[str, int] = {}
        for log in logs:
            category_totals[log.category] = category_totals.get(log.category, 0) + log.duration_minutes

        breakdown: list[CategoryBreakdown] = []
        for category, minutes in category_totals.items():
            percentage = round((minutes / total_minutes) * 100, 1) if total_minutes > 0 else 0.0
            breakdown.append(CategoryBreakdown(category=category, total_minutes=minutes, percentage=percentage))

        breakdown.sort(key=lambda item: item.total_minutes, reverse=True)
        return AnalyticsSummary(total_logs=total_logs, total_minutes=total_minutes, average_focus_score=average_focus, planned_daily_minutes=planned_daily_minutes, category_breakdown=breakdown)


# ==============================================================================
# FILE EXPLANATION: application/analytics/get_summary.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - Core Analytics Engine of your app.
#    - Operation performed: READS activity logs (optionally filtered by date)
#      and "Daily" timetable targets, then computes total time, average focus
#      score, and percentage breakdown per category.
#    - Does NOT create, update, or delete any database records.
#
# 2. FLOW POSITION:
#    [analytics_router.py] --(calls execute)--> [GetAnalyticsSummaryUseCase]
#      --(reads via ports)--> [LogRepository & TimetableRepository]
#      --(returns AnalyticsSummary)--> [analytics_router.py]
#
# 3. CLASS & METHOD BREAKDOWN:
#    - class GetAnalyticsSummaryUseCase:
#        Orchestrates reading data from two repositories and calculating metrics.
#    - def __init__(self, log_repo, timetable_repo):
#        Receives both repository ports via constructor injection.
#    - def execute(self, start_date, end_date):
#        1) Fetches filtered logs and daily timetable targets.
#        2) Handles the empty-logs edge case cleanly (returns zeros, avoids division by zero).
#        3) Sums minutes per category using a dictionary (category_totals).
#        4) Converts dictionary items into sorted CategoryBreakdown objects (highest first).
# ==============================================================================