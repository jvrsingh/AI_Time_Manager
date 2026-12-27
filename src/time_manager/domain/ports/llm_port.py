from typing import Protocol
from time_manager.domain.entities.coach_entity import CoachReport


class LLMProviderError(Exception):
    pass


class LLMProvider(Protocol):
    def generate_coaching(self, system_prompt: str, user_prompt: str) -> CoachReport: ...


# FLOW:
# 1. Abstract interface (Protocol) defining what any LLM adapter must implement.
# 2. application/ai/ai_coach_service.py depends ONLY on this port (never on Gemini directly).
# 3. infrastructure/llm/gemini_client.py implements this port; swap to OpenAI/Ollama later with zero service changes.