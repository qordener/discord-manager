import { Component, inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { DiscordService, CommandLog, BotConfig } from '../../core/discord';

@Component({
  selector: 'app-overview',
  imports: [CommonModule],
  templateUrl: './overview.html',
  styleUrl: './overview.scss',
})
export class OverviewComponent implements OnInit {
  private discordService = inject(DiscordService);

  config: BotConfig | null = null;
  logs: CommandLog[] = [];

  ngOnInit() {
    this.discordService.getConfig().subscribe(c => (this.config = c));
    this.discordService.getLogs().subscribe(l => (this.logs = l));
  }
}
