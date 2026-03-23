import os
import aiohttp
from loguru import logger

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")

_histories: dict[int, list[dict]] = {}
MAX_HISTORY = 10

SYSTEM_PROMPT = """Tu es l'assistant IA local du serveur Discord. Tu es utile, concis et bienveillant.
Tu réponds en français par défaut sauf si on te parle dans une autre langue."""


async def ask(user_id: int, question: str) -> str:
    history = _histories.setdefault(user_id, [])
    history.append({"role": "user", "content": question})

    if len(history) > MAX_HISTORY * 2:
        history = history[-(MAX_HISTORY * 2):]
        _histories[user_id] = history

    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{OLLAMA_BASE_URL}/api/chat",
                json={"model": OLLAMA_MODEL, "messages": messages, "stream": False},
                timeout=aiohttp.ClientTimeout(total=60),
            ) as resp:
                resp.raise_for_status()
                data = await resp.json()
                answer = data["message"]["content"]
                history.append({"role": "assistant", "content": answer})
                return answer
    except aiohttp.ClientConnectorError:
        logger.error("Ollama non accessible — vérifie que le service tourne (ollama serve)")
        return "Le modèle local est indisponible. Essaie `/ask` pour utiliser Claude."
    except Exception as e:
        logger.error(f"Erreur Ollama : {e}")
        return "Désolé, une erreur s'est produite avec le modèle local."


def clear_history(user_id: int) -> None:
    _histories.pop(user_id, None)
