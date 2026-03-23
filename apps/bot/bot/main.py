import asyncio
import os
from pathlib import Path

import discord
from discord.ext import commands
from dotenv import load_dotenv
from loguru import logger

load_dotenv()

COGS = [
    "bot.cogs.admin",
    "bot.cogs.ai",
    "bot.cogs.utils",
    "bot.cogs.welcome",
    "bot.cogs.poll",
    "bot.cogs.stats",
]


class DiscordManager(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True

        super().__init__(
            command_prefix="!",
            intents=intents,
            description="Discord Manager Bot — propulsé par Claude AI",
        )

    async def setup_hook(self) -> None:
        for cog in COGS:
            try:
                await self.load_extension(cog)
                logger.info(f"Cog chargé : {cog}")
            except Exception as e:
                logger.error(f"Erreur chargement {cog} : {e}")

        guild_id = os.getenv("DISCORD_GUILD_ID")
        if guild_id:
            guild = discord.Object(id=int(guild_id))
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            logger.info(f"Slash commands synchonisées sur le serveur {guild_id}")

    async def on_ready(self) -> None:
        logger.success(f"Connecté en tant que {self.user} (ID: {self.user.id})")
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="votre serveur | /help",
            )
        )


async def main() -> None:
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise ValueError("DISCORD_TOKEN manquant dans .env")

    bot = DiscordManager()
    async with bot:
        await bot.start(token)


if __name__ == "__main__":
    asyncio.run(main())
