export const CHANNEL_TYPES: Record<number, { label: string; icon: string }> = {
  0:  { label: 'Texte',        icon: '#'  },
  2:  { label: 'Vocal',        icon: '🔊' },
  4:  { label: 'Catégorie',    icon: '📁' },
  5:  { label: 'Annonces',     icon: '📢' },
  13: { label: 'Conférence',   icon: '🎭' },
  15: { label: 'Forum',        icon: '💬' },
  16: { label: 'Médias',       icon: '🖼️' },
};

export interface Channel {
  id: string;
  name: string;
  type: number;
  parentId: string | null;
  position: number;
}

export interface ChannelCategory {
  id: string | null;
  name: string;
  channels: Channel[];
}

export interface RuleItem {
  id: string;
  emoji: string;
  title: string;
  description: string;
}

export interface RulesConfig {
  title: string;
  intro: string;
  rules: RuleItem[];
  footer: string;
  color: string;
}

export interface CommandLog {
  userId: string;
  command: string;
  guildId: string;
  timestamp: Date;
}

export interface BotConfig {
  prefix: string;
  aiEnabled: boolean;
  moderationEnabled: boolean;
}
