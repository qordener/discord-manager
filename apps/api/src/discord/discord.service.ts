import { Injectable } from '@nestjs/common';
import { CommandLog, BotConfig, Channel, ChannelCategory, RulesConfig, RuleItem } from '@discord-manager/shared-types';

const DISCORD_API = 'https://discord.com/api/v10';

@Injectable()
export class DiscordService {
  private logs: CommandLog[] = [];

  private rules: RulesConfig = {
    title: '📜 Règlement du serveur',
    intro: 'Bienvenue ! Merci de lire et respecter ces règles pour garantir une communauté agréable pour tous.',
    rules: [
      {
        id: '1',
        emoji: '🔞',
        title: 'Serveur adultes (+18)',
        description: 'Ce serveur est exclusivement réservé aux personnes majeures. Tout membre mineur sera banni immédiatement et définitivement.',
      },
      {
        id: '2',
        emoji: '🤝',
        title: 'Respect mutuel',
        description: 'Traitez chaque membre avec respect. Les insultes, le harcèlement, la discrimination ou toute forme de toxicité sont strictement interdits.',
      },
      {
        id: '3',
        emoji: '📌',
        title: 'Contenu approprié aux salons',
        description: 'Postez vos messages dans les salons correspondants. Lisez la description de chaque salon avant d\'y écrire.',
      },
      {
        id: '4',
        emoji: '🚫',
        title: 'Zéro spam',
        description: 'Les messages répétitifs, les majuscules abusives, les mentions inutiles et la publicité non autorisée sont interdits.',
      },
      {
        id: '5',
        emoji: '🔒',
        title: 'Vie privée',
        description: 'Ne partagez jamais d\'informations personnelles d\'autres membres (photos, adresses, numéros…) sans leur consentement explicite.',
      },
      {
        id: '6',
        emoji: '⚖️',
        title: 'Légalité',
        description: 'Tout contenu illégal (piratage, menaces, contenus choquants non consentis…) entraîne un bannissement permanent et peut faire l\'objet d\'un signalement aux autorités.',
      },
      {
        id: '7',
        emoji: '🛡️',
        title: 'Décisions de la modération',
        description: 'Les décisions des modérateurs et administrateurs sont finales. En cas de désaccord, contactez un admin en message privé, calmement.',
      },
      {
        id: '8',
        emoji: '📋',
        title: 'CGU Discord',
        description: 'Les conditions d\'utilisation de Discord s\'appliquent à tout moment : discord.com/terms',
      },
    ],
    footer: 'Le non-respect de ces règles peut entraîner un avertissement, un kick ou un bannissement selon la gravité.',
    color: '#5865f2',
  };

  private config: BotConfig = {
    prefix: '!',
    aiEnabled: true,
    moderationEnabled: true,
  };

  getConfig() {
    return this.config;
  }

  logCommand(data: { userId: string; command: string; guildId: string }) {
    const entry: CommandLog = { ...data, timestamp: new Date() };
    this.logs.unshift(entry);
    if (this.logs.length > 500) this.logs.pop();
    return { ok: true };
  }

  getLogs() {
    return this.logs.slice(0, 100);
  }

  getRules(): RulesConfig {
    return this.rules;
  }

  updateRules(data: Partial<RulesConfig>): RulesConfig {
    if (data.title !== undefined) this.rules.title = data.title;
    if (data.intro !== undefined) this.rules.intro = data.intro;
    if (data.footer !== undefined) this.rules.footer = data.footer;
    if (data.color !== undefined) this.rules.color = data.color;
    if (data.rules !== undefined) this.rules.rules = data.rules;
    return this.rules;
  }

  async getChannels(): Promise<ChannelCategory[]> {
    const token = process.env['DISCORD_TOKEN'];
    const guildId = process.env['DISCORD_GUILD_ID'];

    if (!token || !guildId) {
      return [];
    }

    const res = await fetch(`${DISCORD_API}/guilds/${guildId}/channels`, {
      headers: { Authorization: `Bot ${token}` },
    });

    if (!res.ok) return [];

    const raw: Channel[] = await res.json() as Channel[];
    const sorted = [...raw].sort((a, b) => a.position - b.position);

    const categories = sorted.filter(c => c.type === 4);
    const uncategorized = sorted.filter(c => c.type !== 4 && c.parentId === null);

    const result: ChannelCategory[] = categories.map(cat => ({
      id: cat.id,
      name: cat.name,
      channels: sorted.filter(c => c.parentId === cat.id),
    }));

    if (uncategorized.length > 0) {
      result.unshift({ id: null, name: 'Sans catégorie', channels: uncategorized });
    }

    return result;
  }
}
