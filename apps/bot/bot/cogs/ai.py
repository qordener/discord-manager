import discord
from discord import app_commands
from discord.ext import commands
from loguru import logger

from bot.services import claude, ollama, router
from bot.services.router import LLMProvider


class AI(commands.Cog):
    """Commandes IA — Claude, Ollama, et routeur automatique."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="ask", description="Pose une question à l'IA du serveur")
    @app_commands.describe(question="Ta question")
    async def ask(self, interaction: discord.Interaction, question: str) -> None:
        await interaction.response.defer(thinking=True)
        answer, provider = await router.ask(interaction.user.id, question)
        color = discord.Color.blurple() if provider == LLMProvider.CLAUDE else discord.Color.green()
        provider_label = "Claude" if provider == LLMProvider.CLAUDE else "Mistral (local)"
        embed = discord.Embed(description=answer, color=color)
        embed.set_footer(text=f"Question de {interaction.user.display_name} • Propulsé par {provider_label}")
        await interaction.followup.send(embed=embed)
        logger.info(f"[AI/{provider}] {interaction.user} : {question[:50]}...")

    @app_commands.command(name="ask-local", description="Pose une question au modèle IA local (Ollama/Mistral)")
    @app_commands.describe(question="Ta question")
    async def ask_local(self, interaction: discord.Interaction, question: str) -> None:
        await interaction.response.defer(thinking=True)
        answer = await ollama.ask(interaction.user.id, question)
        embed = discord.Embed(
            description=answer,
            color=discord.Color.green(),
        )
        embed.set_footer(text=f"Question de {interaction.user.display_name} • Propulsé par Mistral (local)")
        await interaction.followup.send(embed=embed)
        logger.info(f"[AI-Local] {interaction.user} : {question[:50]}...")

    @app_commands.command(name="clear", description="Efface ton historique de conversation avec l'IA")
    async def clear_history(self, interaction: discord.Interaction) -> None:
        router.clear_history(interaction.user.id)
        await interaction.response.send_message("Historique effacé.", ephemeral=True)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(AI(bot))
