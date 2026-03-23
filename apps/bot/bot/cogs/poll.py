import discord
from discord import app_commands
from discord.ext import commands
from loguru import logger

VOTE_EMOJIS = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣"]


class Poll(commands.Cog):
    """Commandes de sondage."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="poll", description="Crée un sondage Oui/Non")
    @app_commands.describe(question="La question du sondage")
    async def poll(self, interaction: discord.Interaction, question: str) -> None:
        embed = discord.Embed(
            title="📊 Sondage",
            description=question,
            color=discord.Color.blurple(),
        )
        embed.set_footer(text=f"Sondage créé par {interaction.user.display_name}")

        await interaction.response.send_message(embed=embed)
        message = await interaction.original_response()
        await message.add_reaction("👍")
        await message.add_reaction("👎")
        await message.add_reaction("🤷")
        logger.info(f"[Poll] {interaction.user} : {question[:50]}")

    @app_commands.command(name="poll-choice", description="Crée un sondage à choix multiples (max 5 options)")
    @app_commands.describe(
        question="La question du sondage",
        options="Options séparées par | (ex: Option A|Option B|Option C)",
    )
    async def poll_choice(
        self, interaction: discord.Interaction, question: str, options: str
    ) -> None:
        choices = [o.strip() for o in options.split("|") if o.strip()]
        if len(choices) < 2:
            await interaction.response.send_message(
                "Minimum 2 options requises, séparées par `|`.", ephemeral=True
            )
            return
        if len(choices) > 5:
            await interaction.response.send_message(
                "Maximum 5 options autorisées.", ephemeral=True
            )
            return

        lines = [f"{VOTE_EMOJIS[i]} {choice}" for i, choice in enumerate(choices)]
        embed = discord.Embed(
            title="📊 Sondage",
            description=f"**{question}**\n\n" + "\n".join(lines),
            color=discord.Color.blurple(),
        )
        embed.set_footer(text=f"Sondage créé par {interaction.user.display_name}")

        await interaction.response.send_message(embed=embed)
        message = await interaction.original_response()
        for i in range(len(choices)):
            await message.add_reaction(VOTE_EMOJIS[i])
        logger.info(f"[Poll-Choice] {interaction.user} : {question[:50]} ({len(choices)} options)")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Poll(bot))
