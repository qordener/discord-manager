import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { CommandLog, BotConfig, ChannelCategory, RulesConfig } from '@discord-manager/shared-types';

export type { CommandLog, BotConfig, ChannelCategory, RulesConfig };

const API_URL = 'http://localhost:3000';

@Injectable({ providedIn: 'root' })
export class DiscordService {
  private http = inject(HttpClient);

  getConfig(): Observable<BotConfig> {
    return this.http.get<BotConfig>(`${API_URL}/discord/config`);
  }

  getLogs(): Observable<CommandLog[]> {
    return this.http.get<CommandLog[]>(`${API_URL}/discord/logs`);
  }

  getChannels(): Observable<ChannelCategory[]> {
    return this.http.get<ChannelCategory[]>(`${API_URL}/discord/channels`);
  }

  getRules(): Observable<RulesConfig> {
    return this.http.get<RulesConfig>(`${API_URL}/discord/rules`);
  }

  updateRules(rules: RulesConfig): Observable<RulesConfig> {
    return this.http.put<RulesConfig>(`${API_URL}/discord/rules`, rules);
  }
}
