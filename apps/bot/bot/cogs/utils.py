import platform
import time

import discord
from discord import app_commands
from discord.ext import commands

START_TIME = time.time()


class Utils(commands.Cog):
    """Commandes utilitaires."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="ping", description="Vérifie la latence du bot")
    async def ping(self, interaction: discord.Interaction) -> None:
        latency = round(self.bot.latency * 1000)
        color = discord.Color.green() if latency < 100 else discord.Color.orange()
        embed = discord.Embed(title="Pong!", color=color)
        embed.add_field(name="Latence", value=f"{latency}ms")
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="serverinfo", description="Informations sur le serveur")
    async def serverinfo(self, interaction: discord.Interaction) -> None:
        guild = interaction.guild
        embed = discord.Embed(title=guild.name, color=discord.Color.blurple())
        embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
        embed.add_field(name="Membres", value=guild.member_count)
        embed.add_field(name="Salons", value=len(guild.channels))
        embed.add_field(name="Roles", value=len(guild.roles))
        embed.add_field(name="Créé le", value=guild.created_at.strftime("%d/%m/%Y"))
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="uptime", description="Temps de fonctionnement du bot")
    async def uptime(self, interaction: discord.Interaction) -> None:
        elapsed = int(time.time() - START_TIME)
        h, rem = divmod(elapsed, 3600)
        m, s = divmod(rem, 60)
        await interaction.response.send_message(f"En ligne depuis **{h}h {m}m {s}s**")

    @app_commands.command(name="channels", description="Liste tous les salons du serveur")
    async def channels(self, interaction: discord.Interaction) -> None:
        guild = interaction.guild
        ICONS = {
            discord.ChannelType.text: "#",
            discord.ChannelType.voice: "🔊",
            discord.ChannelType.stage_voice: "🎭",
            discord.ChannelType.news: "📢",
            discord.ChannelType.forum: "💬",
        }

        categories = sorted(
            [c for c in guild.channels if isinstance(c, discord.CategoryChannel)],
            key=lambda c: c.position,
        )
        uncategorized = [
            c for c in guild.channels
            if not isinstance(c, discord.CategoryChannel) and c.category is None
        ]

        lines: list[str] = []
        if uncategorized:
            lines.append("**Sans catégorie**")
            for ch in sorted(uncategorized, key=lambda c: c.position):
                lines.append(f"  {ICONS.get(ch.type, '?')} {ch.name}")

        for cat in categories:
            children = sorted(cat.channels, key=lambda c: c.position)
            lines.append(f"\n**📁 {cat.name}** ({len(children)})")
            for ch in children:
                lines.append(f"  {ICONS.get(ch.type, '?')} {ch.name}")

        embed = discord.Embed(
            title=f"Salons de {guild.name}",
            description="\n".join(lines) or "Aucun salon",
            color=discord.Color.blurple(),
        )
        embed.set_footer(text=f"{len([c for c in guild.channels if not isinstance(c, discord.CategoryChannel)])} salons au total")
        await interaction.response.send_message(embed=embed, ephemeral=True)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Utils(bot))
