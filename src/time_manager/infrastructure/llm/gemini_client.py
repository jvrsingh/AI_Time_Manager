import json
import time
from google import genai
from google.genai import types
from time_manager.domain.entities.coach_entity import CoachReport
from time_manager.domain.ports.llm_port import LLMProviderError


class GeminiLLMClient:
    def __init__(self, api_key: str, model_name: str = "gemini-3.5-flash-lite", max_retries: int = 3) -> None:
        self._api_key = api_key
        self._model_name = model_name
        self._max_retries = max_retries

    def generate_coaching(self, system_prompt: str, user_prompt: str) -> CoachReport:
        if not self._api_key:
            raise LLMProviderError("GEMINI_API_KEY is missing in .env.")

        client = genai.Client(api_key=self._api_key)
        config = types.GenerateContentConfig(system_instruction=system_prompt, response_mime_type="application/json", temperature=0.3)

        last_error: Exception | None = None
        for attempt in range(1, self._max_retries + 1):
            try:
                response = client.models.generate_content(model=self._model_name, contents=user_prompt, config=config)
                data = json.loads(response.text)
                return CoachReport(summary=data.get("summary", ""), wins=data.get("wins", []), gaps=data.get("gaps", []), action_plan=data.get("action_plan", []), model_used=self._model_name)
            except json.JSONDecodeError as exc:
                raise LLMProviderError("Gemini returned invalid JSON.") from exc
            except Exception as exc:
                last_error = exc
                if ("503" in str(exc) or "429" in str(exc)) and attempt < self._max_retries:
                    time.sleep(attempt * 2)
                    continue
                raise LLMProviderError(f"Gemini API call failed: {exc}") from exc

        raise LLMProviderError(f"Gemini API call failed after retries: {last_error}")


# FLOW:
# 1. Instantiated in api/dependencies.py with settings.gemini_api_key and settings.gemini_model.
# 2. Calls Gemini up to max_retries times, sleeping 2s then 4s automatically on temporary 503/429 spikes.
# 3. Parses Gemini's JSON response into a CoachReport entity and returns it to AiCoachService.