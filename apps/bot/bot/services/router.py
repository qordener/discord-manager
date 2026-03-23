"""
Routeur LLM — décide entre Claude et Ollama selon le mode configuré.

Modes (variable ROUTER_MODE dans .env) :
  privacy  — Ollama si le message contient des données potentiellement sensibles
  cost     — Ollama par défaut, Claude si question complexe détectée
  claude   — tout sur Claude (comportement original)
  ollama   — tout sur Ollama (test local)
"""
import os
import re
from enum import StrEnum

from loguru import logger

from bot.services import claude, ollama

ROUTER_MODE = os.getenv("ROUTER_MODE", "privacy")

# Patterns qui suggèrent des données sensibles (noms, pseudos, IDs Discord)
_SENSITIVE_PATTERNS = [
    r"<@!?\d+>",           # mention Discord @user
    r"<#\d+>",             # mention de salon
    r"\b\d{17,19}\b",      # ID Discord (snowflake)
    r"\blog\b",            # demande de logs
    r"\bhistorique\b",
    r"\bmodération\b",
    r"\bban\b",
    r"\bkick\b",
]

# Mots-clés qui indiquent une question complexe (→ Claude)
_COMPLEX_PATTERNS = [
    r"\bexplique\b",
    r"\banalyse\b",
    r"\bcomment\b",
    r"\bpourquoi\b",
    r"\brédige\b",
    r"\bécris\b",
    r"\bcréer?\b",
    r"\bcode\b",
]


class LLMProvider(StrEnum):
    CLAUDE = "claude"
    OLLAMA = "ollama"


def _is_sensitive(message: str) -> bool:
    text = message.lower()
    return any(re.search(p, text) for p in _SENSITIVE_PATTERNS)


def _is_complex(message: str) -> bool:
    text = message.lower()
    return any(re.search(p, text) for p in _COMPLEX_PATTERNS)


def route(message: str) -> LLMProvider:
    """Retourne le provider à utiliser pour ce message."""
    mode = ROUTER_MODE.lower()

    if mode == "claude":
        return LLMProvider.CLAUDE
    if mode == "ollama":
        return LLMProvider.OLLAMA

    if mode == "privacy":
        if _is_sensitive(message):
            logger.debug(f"[Router] Données sensibles détectées → Ollama")
            return LLMProvider.OLLAMA
        return LLMProvider.CLAUDE

    if mode == "cost":
        if _is_complex(message):
            logger.debug(f"[Router] Question complexe détectée → Claude")
            return LLMProvider.CLAUDE
        return LLMProvider.OLLAMA

    # Défaut
    return LLMProvider.CLAUDE


async def ask(user_id: int, question: str) -> tuple[str, LLMProvider]:
    """Pose la question au bon provider. Retourne (réponse, provider utilisé)."""
    provider = route(question)
    if provider == LLMProvider.OLLAMA:
        answer = await ollama.ask(user_id, question)
    else:
        answer = await claude.ask(user_id, question)
    return answer, provider


def clear_history(user_id: int) -> None:
    claude.clear_history(user_id)
    ollama.clear_history(user_id)
