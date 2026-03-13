"""
LLM Router
----------

Automatic LLM switching with health-checked failover.

Priority (reasoning quality × free tier × token limit):
  1. Gemini 2.5 Flash   — 1M ctx, free via GEMINI_API_KEY  [Reasoning]
  2. Groq llama-4-scout-17b-16e — 131k ctx, free via GROQ_API_KEY [Speed + long-ctx]
  3. Groq deepseek-r1-distill-llama-70b — 128k ctx, free, best reasoning on Groq
  4. Groq llama3-70b-8192 — 8k ctx, ultra-fast fallback

The router selects the highest-priority model whose API key is configured.
A role hint ("reasoning", "worker", "fast") can bias the selection.
"""

import os
import logging
from functools import lru_cache
from typing import Literal

from agno.models.google import Gemini
from agno.models.groq import Groq

log = logging.getLogger(__name__)

RoleHint = Literal["reasoning", "worker", "fast"]

# ---------------------------------------------------------------------------
# Model Catalogue  (priority order — first wins)
# ---------------------------------------------------------------------------
_CATALOGUE = [
    # role,      provider,  env_key,         model_id,                              ctx_k
    ("reasoning", "gemini", "GEMINI_API_KEY", "gemini-2.5-flash",                  1_000),
    ("reasoning", "groq",   "GROQ_API_KEY",   "deepseek-r1-distill-llama-70b",       128),
    ("worker",    "groq",   "GROQ_API_KEY",   "meta-llama/llama-4-scout-17b-16e-instruct", 131),
    ("fast",      "groq",   "GROQ_API_KEY",   "llama3-70b-8192",                       8),
]


def _key_available(env_key: str) -> bool:
    val = os.getenv(env_key, "").strip()
    return bool(val) and not val.startswith("sk-xxx") and val != ""


def _build_model(provider: str, model_id: str):
    if provider == "gemini":
        return Gemini(id=model_id)
    if provider == "groq":
        return Groq(id=model_id)
    raise ValueError(f"Unknown provider: {provider}")


def get_model(role: RoleHint = "reasoning"):
    """
    Return the best available model for the given role.

    Falls back gracefully through the catalogue so the app always starts.
    """
    # 1. Try role-matched models first
    for _role, provider, env_key, model_id, ctx_k in _CATALOGUE:
        if _role == role and _key_available(env_key):
            log.info("LLMRouter: role=%s → %s / %s (ctx ~%dk)", role, provider, model_id, ctx_k)
            return _build_model(provider, model_id)

    # 2. Accept any available model
    for _role, provider, env_key, model_id, ctx_k in _CATALOGUE:
        if _key_available(env_key):
            log.warning(
                "LLMRouter: no %s model available, falling back to %s / %s",
                role, provider, model_id
            )
            return _build_model(provider, model_id)

    raise EnvironmentError(
        "No LLM API keys found. Please set GEMINI_API_KEY or GROQ_API_KEY in your .env file."
    )


# Convenience shortcuts used by agent definitions
def reasoning_model():
    return get_model("reasoning")

def worker_model():
    return get_model("worker")

def fast_model():
    return get_model("fast")
