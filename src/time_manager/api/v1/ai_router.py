from fastapi import APIRouter, Depends, HTTPException, status
from time_manager.api.dependencies import get_ai_coach_service
from time_manager.api.schemas.ai_schema import CoachRequest, CoachResponse
from time_manager.application.ai.ai_coach_service import AiCoachService
from time_manager.domain.ports.llm_port import LLMProviderError

router = APIRouter(prefix="/api/v1/ai", tags=["AI Coach"])


@router.post("/coach", response_model=CoachResponse, status_code=status.HTTP_200_OK)
def run_ai_coach(payload: CoachRequest, service: AiCoachService = Depends(get_ai_coach_service)):
    try:
        return service.generate_report(start_date=payload.start_date, end_date=payload.end_date, user_question=payload.user_question)
    except LLMProviderError as exc:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(exc)) from exc


# FLOW:
# 1. Receives HTTP POST /api/v1/ai/coach with validated CoachRequest payload.
# 2. Delegates to injected AiCoachService.generate_report().
# 3. Translates LLMProviderError into HTTP 502 Bad Gateway; returns CoachResponse (200 OK) on success.