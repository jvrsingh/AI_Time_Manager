from datetime import date, timedelta
import streamlit as st
from dashboard.api_client import DashboardApiClient, DashboardApiError


class TimeManagerDashboard:
    def __init__(self, api_client: DashboardApiClient) -> None:
        self._api_client = api_client

    def render(self) -> None:
        st.set_page_config(page_title="AI Time Manager", layout="wide")
        st.title("Personal AI Time Manager Dashboard")

        start_str, end_str = self._render_sidebar_filters()

        try:
            summary = self._api_client.get_summary(start_date=start_str, end_date=end_str)
            logs = self._api_client.get_logs(start_date=start_str, end_date=end_str)
            timetable = self._api_client.get_timetable()
        except DashboardApiError as exc:
            st.error(str(exc))
            return

        self._render_kpis(summary)
        st.divider()
        self._render_category_chart(summary)
        st.divider()
        self._render_logs_table(logs)
        self._render_timetable_table(timetable)
        self._render_ai_coach(start_str, end_str)

    def _render_sidebar_filters(self) -> tuple[str | None, str | None]:
        st.sidebar.header("Date Filter")
        use_filter = st.sidebar.checkbox("Filter by date range", value=False)
        if not use_filter:
            return None, None

        today = date.today()
        start_date = st.sidebar.date_input("Start Date", value=today - timedelta(days=7))
        end_date = st.sidebar.date_input("End Date", value=today)
        return start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d")

    def _render_kpis(self, summary: dict) -> None:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Logs", summary["total_logs"])
        col2.metric("Total Minutes", summary["total_minutes"])
        col3.metric("Avg Focus Score", f"{summary['average_focus_score']} / 5")
        col4.metric("Planned Daily (min)", summary["planned_daily_minutes"])

    def _render_category_chart(self, summary: dict) -> None:
        st.subheader("Time Spent by Category")
        breakdown = summary["category_breakdown"]
        if not breakdown:
            st.info("No activity logs found for the selected date range.")
            return

        chart_data = {item["category"]: item["total_minutes"] for item in breakdown}
        st.bar_chart(chart_data)

    def _render_logs_table(self, logs: list[dict]) -> None:
        st.subheader("Activity Logs")
        if not logs:
            st.info("No logs to display.")
            return
        st.dataframe(logs, use_container_width=True)

    def _render_timetable_table(self, timetable: list[dict]) -> None:
        st.subheader("Planned Timetable")
        if not timetable:
            st.info("No timetable entries created yet. Add them via Swagger UI (/docs).")
            return
        st.dataframe(timetable, use_container_width=True)

    def _render_ai_coach(self, start_date: str | None, end_date: str | None) -> None:
        st.divider()
        st.subheader("Ask My AI Coach")
        user_question = st.text_input("Ask a question about your productivity:", value="Where am I falling behind compared to my timetable?")

        if st.button("Generate Coaching Report", type="primary"):
            with st.spinner("Analyzing your logs and timetable with Gemini..."):
                try:
                    report = self._api_client.get_ai_coach_report(start_date=start_date, end_date=end_date, user_question=user_question)
                    st.info(report.get("summary", ""))
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**Wins**")
                        for item in report.get("wins", []):
                            st.markdown(f"- {item}")
                    with col2:
                        st.markdown("**Gaps**")
                        for item in report.get("gaps", []):
                            st.markdown(f"- {item}")
                    st.markdown("**Action Plan**")
                    for idx, step in enumerate(report.get("action_plan", []), start=1):
                        st.markdown(f"{idx}. {step}")
                    st.caption(f"Model used: {report.get('model_used', 'unknown')}")
                except DashboardApiError as exc:
                    st.error(str(exc))


def main() -> None:
    api_client = DashboardApiClient(base_url="http://127.0.0.1:8000")
    dashboard = TimeManagerDashboard(api_client=api_client)
    dashboard.render()


if __name__ == "__main__":
    main()


# ==============================================================================
# FILE EXPLANATION: dashboard/app.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - Visual Web UI for your Personal AI Time Manager (Phase 3.2 + Phase 4.3).
#    - Operation performed: Displays KPI cards (total logs, total minutes,
#      average focus score, planned daily minutes), a category bar chart,
#      activity logs, planned timetable, and the "Ask My AI Coach" panel.
#    - Pure presentation layer: does zero SQL, business math, or direct LLM calls.
#
# 2. FLOW POSITION:
#    [Browser (localhost:8501)] <--renders--> [TimeManagerDashboard (app.py)]
#      --(calls)--> [DashboardApiClient (api_client.py)] --(HTTP GET/POST)--> [FastAPI]
#
# 3. CLASS & METHOD BREAKDOWN:
#    - class TimeManagerDashboard:
#        Organizes the Streamlit page into clean, single-responsibility sections.
#    - def render(self):
#        Main page flow: reads sidebar date filter, fetches data from FastAPI,
#        and renders KPIs, chart, logs table, timetable table, and AI Coach panel.
#    - def _render_sidebar_filters(self):
#        Draws the optional Start/End Date picker in the left sidebar.
#    - def _render_kpis(self, summary):
#        Displays the 4 top metric cards side by side using st.columns(4).
#    - def _render_category_chart(self, summary):
#        Converts category_breakdown into a dict and plots a bar chart.
#    - def _render_logs_table / _render_timetable_table:
#        Displays your raw activity logs and timetable entries as interactive tables.
#    - def _render_ai_coach(self, start_date, end_date):
#        Renders the Phase 4 "Ask My AI Coach" section using the sidebar's active date range.
#        Calls DashboardApiClient.get_ai_coach_report() on button click, displays a spinner,
#        and renders Summary, Wins, Gaps, Action Plan, and Model Used cleanly on screen.
#    - def main():
#        Composition Root: wires DashboardApiClient into TimeManagerDashboard and renders it.
# ==============================================================================