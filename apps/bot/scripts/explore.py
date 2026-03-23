"""
explore.py — Explore et répertorie les salons du serveur Discord dans le terminal.
Usage : python scripts/explore.py
"""
import asyncio
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import aiohttp
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '../.env'))

DISCORD_API = 'https://discord.com/api/v10'

CHANNEL_ICONS = {
    0:  '#  ',   # text
    2:  '🔊 ',   # voice
    4:  '📁 ',   # category
    5:  '📢 ',   # announcement
    13: '🎭 ',   # stage
    15: '💬 ',   # forum
    16: '🖼️ ',   # media
}

CHANNEL_LABELS = {
    0: 'texte', 2: 'vocal', 4: 'catégorie',
    5: 'annonces', 13: 'conférence', 15: 'forum', 16: 'médias',
}


async def fetch(session: aiohttp.ClientSession, endpoint: str) -> dict | list:
    token = os.getenv('DISCORD_TOKEN')
    async with session.get(
        f'{DISCORD_API}{endpoint}',
        headers={'Authorization': f'Bot {token}'},
    ) as resp:
        resp.raise_for_status()
        return await resp.json()


async def explore():
    token = os.getenv('DISCORD_TOKEN')
    guild_id = os.getenv('DISCORD_GUILD_ID')

    if not token or not guild_id:
        print('❌  DISCORD_TOKEN ou DISCORD_GUILD_ID manquant dans .env')
        return

    async with aiohttp.ClientSession() as session:
        guild     = await fetch(session, f'/guilds/{guild_id}')
        channels  = await fetch(session, f'/guilds/{guild_id}/channels')
        roles     = await fetch(session, f'/guilds/{guild_id}/roles')

    channels.sort(key=lambda c: (c.get('position', 0)))

    categories = {c['id']: c for c in channels if c['type'] == 4}
    grouped: dict[str | None, list] = {None: []}
    for cat_id in categories:
        grouped[cat_id] = []
    for ch in channels:
        if ch['type'] == 4:
            continue
        pid = ch.get('parent_id')
        if pid in grouped:
            grouped[pid].append(ch)
        else:
            grouped[None].append(ch)

    # ── En-tête ──────────────────────────────────────────────────────────────
    print()
    print(f'  🖥️  Serveur  : {guild["name"]}')
    print(f'  👥 Membres  : {guild.get("approximate_member_count", "?")}')
    print(f'  🎭 Rôles    : {len(roles)}')
    print(f'  📡 Salons   : {len([c for c in channels if c["type"] != 4])}')
    print()
    print('─' * 50)

    def print_channel(ch: dict, indent: str = '  '):
        icon  = CHANNEL_ICONS.get(ch['type'], '?  ')
        label = CHANNEL_LABELS.get(ch['type'], 'inconnu')
        print(f'{indent}{icon}{ch["name"]}  [{label}]')

    # ── Sans catégorie ────────────────────────────────────────────────────────
    if grouped[None]:
        print()
        print('  Sans catégorie')
        for ch in grouped[None]:
            print_channel(ch)

    # ── Catégories ────────────────────────────────────────────────────────────
    for cat_id, cat in categories.items():
        children = grouped.get(cat_id, [])
        print()
        print(f'  📁 {cat["name"].upper()}  ({len(children)} salon{"s" if len(children) > 1 else ""})')
        for ch in children:
            print_channel(ch, indent='    ')

    # ── Rôles ─────────────────────────────────────────────────────────────────
    print()
    print('─' * 50)
    print()
    role_names = [r['name'] for r in sorted(roles, key=lambda r: -r['position']) if r['name'] != '@everyone']
    print(f'  🎭 Rôles : {", ".join(role_names) if role_names else "aucun"}')
    print()


if __name__ == '__main__':
    asyncio.run(explore())
