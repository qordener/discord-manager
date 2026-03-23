import os
import aiohttp
from loguru import logger

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:3000")


async def get_config() -> dict:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{API_BASE_URL}/discord/config") as resp:
                return await resp.json()
    except Exception as e:
        logger.warning(f"API non disponible : {e}")
        return {}


async def get_rules() -> dict:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{API_BASE_URL}/discord/rules") as resp:
                return await resp.json()
    except Exception as e:
        logger.warning(f"API non disponible (rules) : {e}")
        return {}


async def log_command(user_id: int, command: str, guild_id: int) -> None:
    try:
        async with aiohttp.ClientSession() as session:
            await session.post(
                f"{API_BASE_URL}/discord/logs",
                json={"userId": str(user_id), "command": command, "guildId": str(guild_id)},
            )
    except Exception as e:
        logger.debug(f"Log API ignoré : {e}")
