# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Architecture

Monorepo NX avec Yarn workspaces — 3 apps + 1 lib partagée :

```
discord-manager/
  apps/
    api/          — API REST NestJS (port 3000)
    dashboard/    — Dashboard Angular 21 (port 4200)
    bot/          — Bot Discord Python 3.12
  libs/
    shared-types/ — Interfaces TypeScript partagées (CommandLog, BotConfig)
  package.json    — Racine Yarn workspaces + NX
  nx.json         — Config NX (cache, layout)
  tsconfig.base.json — Path alias @discord-manager/shared-types
```

Le bot communique avec l'API via HTTP (aiohttp). Le dashboard consomme l'API via HttpClient Angular.

## Lancer le projet

### Depuis la racine (NX)
```bash
yarn install                  # installation unique à la racine

yarn serve                    # API + Dashboard en parallèle
yarn serve:api                # API seule
yarn serve:dashboard          # Dashboard seul
yarn bot                      # Bot Python (Windows)
```

### Bot Python (setup initial)
```bash
cd apps/bot
cp .env.example .env          # remplir les tokens
python -m venv .venv
.venv/Scripts/activate        # Windows
pip install -r requirements.txt
```

### Commandes NX directes
```bash
npx nx run api:serve          # API en dev
npx nx run dashboard:serve    # Dashboard en dev
npx nx run api:build          # Build API
npx nx run dashboard:build    # Build dashboard
npx nx run api:test           # Tests API
npx nx run-many -t build      # Build toutes les apps
npx nx graph                  # Visualiser le graphe de dépendances
```

## Structure du bot Python

- `apps/bot/bot/main.py` — point d'entrée, instancie `DiscordManager`
- `apps/bot/bot/cogs/` — modules de commandes (chargés via `COGS` dans `main.py`)
  - `ai.py` — slash commands `/ask` et `/clear` (Claude API)
  - `admin.py` — `/purge`, `/kick`, `/ban`
  - `utils.py` — `/ping`, `/serverinfo`, `/uptime`
- `apps/bot/bot/services/claude.py` — client Anthropic async avec historique par utilisateur
- `apps/bot/bot/services/api.py` — client HTTP vers l'API NestJS

Pour ajouter un cog : créer `apps/bot/bot/cogs/mon_cog.py` avec `async def setup(bot)`, puis l'ajouter dans `COGS` dans `main.py`.

## Lib partagée

`libs/shared-types/src/index.ts` exporte `CommandLog` et `BotConfig`.

Import dans les apps TS/Angular :
```typescript
import { CommandLog, BotConfig } from '@discord-manager/shared-types';
```

## Variables d'environnement requises

| Variable | Où | Description |
|---|---|---|
| `DISCORD_TOKEN` | apps/bot/.env | Token du bot Discord |
| `DISCORD_GUILD_ID` | apps/bot/.env | ID du serveur (pour sync des slash commands) |
| `ANTHROPIC_API_KEY` | apps/bot/.env | Clé API Anthropic |
| `API_BASE_URL` | apps/bot/.env | URL de l'API NestJS (défaut: http://localhost:3000) |

## Tests

```bash
npx nx run api:test                                      # tous les tests API
npx nx run api:test -- --testNamePattern="DiscordService" # test précis
```
