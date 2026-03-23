from collections import Counter
from datetime import timezone

import discord
from discord import app_commands
from discord.ext import commands
from loguru import logger


class Stats(commands.Cog):
    """Statistiques du serveur Discord."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="stats", description="Statistiques détaillées du serveur")
    async def stats(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer()
        guild = interaction.guild

        status_counts: Counter = Counter()
        for member in guild.members:
            status_counts[str(member.status)] += 1

        online = status_counts.get("online", 0)
        idle = status_counts.get("idle", 0)
        dnd = status_counts.get("dnd", 0)
        offline = status_counts.get("offline", 0)

        text_channels = sum(1 for c in guild.channels if isinstance(c, discord.TextChannel))
        voice_channels = sum(1 for c in guild.channels if isinstance(c, discord.VoiceChannel))
        categories = sum(1 for c in guild.channels if isinstance(c, discord.CategoryChannel))

        bots = sum(1 for m in guild.members if m.bot)
        humans = guild.member_count - bots

        embed = discord.Embed(
            title=f"Statistiques — {guild.name}",
            color=discord.Color.blurple(),
        )
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)

        embed.add_field(
            name="👥 Membres",
            value=f"Total : **{guild.member_count}**\nHumains : {humans} | Bots : {bots}",
            inline=True,
        )
        embed.add_field(
            name="🟢 Présences",
            value=f"En ligne : {online}\nOccupé : {idle}\nNe pas déranger : {dnd}\nHors ligne : {offline}",
            inline=True,
        )
        embed.add_field(
            name="💬 Salons",
            value=f"Texte : {text_channels}\nVocal : {voice_channels}\nCatégories : {categories}",
            inline=True,
        )
        embed.add_field(
            name="🏷️ Rôles",
            value=str(len(guild.roles) - 1),  # -1 pour @everyone
            inline=True,
        )
        embed.add_field(
            name="😀 Emojis",
            value=f"{len(guild.emojis)}/{guild.emoji_limit}",
            inline=True,
        )
        embed.add_field(
            name="📅 Créé le",
            value=guild.created_at.replace(tzinfo=timezone.utc).strftime("%d/%m/%Y"),
            inline=True,
        )

        if guild.owner:
            embed.set_footer(text=f"Propriétaire : {guild.owner.display_name}")

        await interaction.followup.send(embed=embed)
        logger.info(f"[Stats] Demandé par {interaction.user} sur {guild.name}")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Stats(bot))
