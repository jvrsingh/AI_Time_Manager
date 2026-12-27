from time_manager.domain.entities.coach_entity import CoachReport
from time_manager.domain.ports.llm_port import LLMProvider
from time_manager.domain.ports.log_repo import LogRepository
from time_manager.domain.ports.timetable_repo import TimetableRepository


class AiCoachService:
    SYSTEM_PROMPT = (
        "You are an analytical Personal AI Time Manager Coach. "
        "Analyze the user's planned timetable and actual activity logs. "
        "Respond strictly as JSON with keys: "
        "'summary' (string), 'wins' (list of strings), 'gaps' (list of strings), 'action_plan' (list of strings). "
        "Stay grounded strictly in the provided data; do not invent tasks or numbers."
    )

    def __init__(self, log_repo: LogRepository, timetable_repo: TimetableRepository, llm_provider: LLMProvider) -> None:
        self._log_repo = log_repo
        self._timetable_repo = timetable_repo
        self._llm_provider = llm_provider

    def generate_report(self, start_date: str | None = None, end_date: str | None = None, user_question: str = "") -> CoachReport:
        logs = self._log_repo.list_by_date_range(start_date=start_date, end_date=end_date)
        timetable = self._timetable_repo.list_all()

        if not logs:
            return CoachReport(summary="No activity logs found for the selected period.", wins=[], gaps=["No tracked sessions to evaluate yet."], action_plan=["Log at least one work or learning session before requesting coaching."], model_used="none")

        user_prompt = self._build_user_prompt(logs, timetable, start_date, end_date, user_question)
        return self._llm_provider.generate_coaching(system_prompt=self.SYSTEM_PROMPT, user_prompt=user_prompt)

    def _build_user_prompt(self, logs: list, timetable: list, start_date: str | None, end_date: str | None, user_question: str) -> str:
        log_lines = [f"- {l.date} | {l.category} | {l.task_name} | {l.duration_minutes}m | focus {l.focus_score}/5 | notes: {l.notes}" for l in logs]
        plan_lines = [f"- {t.day_of_week} | {t.category} | {t.task_name} | planned {t.planned_minutes}m" for t in timetable]
        date_label = f"{start_date or 'All'} to {end_date or 'Present'}"
        question_line = user_question.strip() or "Give me a concise review of what improved, where I fell behind, and my next action plan."
        return f"Date Range: {date_label}\nQuestion: {question_line}\n\nPlanned Timetable:\n" + ("\n".join(plan_lines) or "None") + "\n\nActual Logs:\n" + "\n".join(log_lines)


# FLOW:
# 1. Called by api/v1/ai_router.py with optional start_date, end_date, and user_question.
# 2. Reads actual logs (LogRepository) and planned schedule (TimetableRepository) from SQLite.
# 3. Short-circuits with a grounded fallback if no logs exist (saves API quota).
# 4. Formats a grounded prompt, calls LLMProvider.generate_coaching(), and returns CoachReport.