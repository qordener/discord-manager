import discord
from discord.ext import commands
from loguru import logger


class Welcome(commands.Cog):
    """Message de bienvenue automatique pour les nouveaux membres."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        channel = member.guild.system_channel
        if channel is None:
            logger.warning(f"Pas de salon système sur {member.guild.name}, bienvenue ignorée")
            return

        embed = discord.Embed(
            title=f"Bienvenue sur {member.guild.name} !",
            description=(
                f"Heureux de t'accueillir, {member.mention} !\n\n"
                f"Tu es le **{member.guild.member_count}ème** membre du serveur.\n"
                f"Utilise `/help` pour découvrir les commandes disponibles."
            ),
            color=discord.Color.green(),
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_footer(text=f"Compte créé le {member.created_at.strftime('%d/%m/%Y')}")

        await channel.send(embed=embed)
        logger.info(f"Bienvenue envoyée pour {member} sur {member.guild.name}")

    @commands.Cog.listener()
    async def on_member_remove(self, member: discord.Member) -> None:
        channel = member.guild.system_channel
        if channel is None:
            return

        await channel.send(f"**{member.display_name}** a quitté le serveur. Au revoir !")
        logger.info(f"Départ de {member} sur {member.guild.name}")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Welcome(bot))
