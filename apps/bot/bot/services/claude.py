import os
from anthropic import AsyncAnthropic
from loguru import logger

# Historique de conversation par utilisateur (userId -> messages)
_histories: dict[int, list[dict]] = {}
MAX_HISTORY = 10

client = AsyncAnthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """Tu es l'assistant IA du serveur Discord. Tu es utile, concis et bienveillant.
Tu réponds en français par défaut sauf si on te parle dans une autre langue.
Tu peux aider avec des questions générales, de la modération, et la gestion du serveur."""


async def ask(user_id: int, question: str) -> str:
    history = _histories.setdefault(user_id, [])
    history.append({"role": "user", "content": question})

    # Limite la fenêtre de contexte
    if len(history) > MAX_HISTORY * 2:
        history = history[-(MAX_HISTORY * 2):]
        _histories[user_id] = history

    try:
        response = await client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=history,
        )
        answer = response.content[0].text
        history.append({"role": "assistant", "content": answer})
        return answer
    except Exception as e:
        logger.error(f"Erreur Claude API : {e}")
        return "Désolé, je rencontre une erreur. Réessaie dans quelques instants."


def clear_history(user_id: int) -> None:
    _histories.pop(user_id, None)
