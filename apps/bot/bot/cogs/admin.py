import discord
from discord import app_commands
from discord.ext import commands
from loguru import logger

from bot.services import api


class Admin(commands.Cog):
    """Commandes d'administration du serveur."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="purge", description="Supprime des messages (admin uniquement)")
    @app_commands.describe(amount="Nombre de messages à supprimer (max 100)")
    @app_commands.default_permissions(manage_messages=True)
    async def purge(self, interaction: discord.Interaction, amount: app_commands.Range[int, 1, 100]) -> None:
        await interaction.response.defer(ephemeral=True)
        deleted = await interaction.channel.purge(limit=amount)
        await interaction.followup.send(f"{len(deleted)} message(s) supprimé(s).", ephemeral=True)
        logger.info(f"[Admin] Purge {len(deleted)} messages par {interaction.user} dans #{interaction.channel}")

    @app_commands.command(name="kick", description="Expulse un membre (admin uniquement)")
    @app_commands.describe(member="Membre à expulser", reason="Raison de l'expulsion")
    @app_commands.default_permissions(kick_members=True)
    async def kick(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "Aucune raison fournie",
    ) -> None:
        await member.kick(reason=reason)
        await interaction.response.send_message(
            f"{member.mention} a été expulsé. Raison : {reason}", ephemeral=True
        )
        logger.info(f"[Admin] Kick {member} par {interaction.user} — {reason}")

    @app_commands.command(name="ban", description="Bannit un membre (admin uniquement)")
    @app_commands.describe(member="Membre à bannir", reason="Raison du bannissement")
    @app_commands.default_permissions(ban_members=True)
    async def ban(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "Aucune raison fournie",
    ) -> None:
        await member.ban(reason=reason)
        await interaction.response.send_message(
            f"{member.mention} a été banni. Raison : {reason}", ephemeral=True
        )
        logger.info(f"[Admin] Ban {member} par {interaction.user} — {reason}")


    @app_commands.command(name="rules", description="Poste et épingle le règlement dans un salon")
    @app_commands.describe(channel="Salon cible (par défaut : salon actuel)")
    @app_commands.default_permissions(manage_messages=True)
    async def rules(
        self,
        interaction: discord.Interaction,
        channel: discord.TextChannel | None = None,
    ) -> None:
        await interaction.response.defer(ephemeral=True)
        target = channel or interaction.channel

        rules_data = await api.get_rules()

        if not rules_data:
            # Fallback si l'API est indisponible
            rules_data = {
                "title": "📜 Règlement du serveur",
                "intro": "Merci de respecter ces règles pour maintenir une bonne ambiance.",
                "rules": [],
                "footer": "Bonne participation à tous !",
                "color": "#5865f2",
            }

        try:
            color_int = int(rules_data.get("color", "#5865f2").lstrip("#"), 16)
        except ValueError:
            color_int = 0x5865f2

        embed = discord.Embed(
            title=rules_data.get("title", "Règlement"),
            description=rules_data.get("intro", ""),
            color=color_int,
        )

        for rule in rules_data.get("rules", []):
            embed.add_field(
                name=f"{rule.get('emoji', '•')} {rule.get('title', '')}",
                value=rule.get("description", ""),
                inline=False,
            )

        embed.set_footer(text=rules_data.get("footer", ""))

        msg = await target.send(embed=embed)
        await msg.pin()

        await interaction.followup.send(
            f"Règlement posté et épinglé dans {target.mention} ✅",
            ephemeral=True,
        )
        logger.info(f"[Admin] Règlement posté dans #{target} par {interaction.user}")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Admin(bot))
