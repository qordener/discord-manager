import { Component, inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { DiscordService, ChannelCategory } from '../../core/discord';
import { CHANNEL_TYPES } from '@discord-manager/shared-types';

@Component({
  selector: 'app-channels',
  imports: [CommonModule],
  templateUrl: './channels.html',
  styleUrl: './channels.scss',
})
export class ChannelsComponent implements OnInit {
  private discordService = inject(DiscordService);

  categories: ChannelCategory[] = [];
  loading = true;
  error = false;

  readonly channelTypes = CHANNEL_TYPES;

  ngOnInit() {
    this.discordService.getChannels().subscribe({
      next: (data) => {
        this.categories = data;
        this.loading = false;
      },
      error: () => {
        this.error = true;
        this.loading = false;
      },
    });
  }

  getIcon(type: number): string {
    return this.channelTypes[type]?.icon ?? '?';
  }

  getLabel(type: number): string {
    return this.channelTypes[type]?.label ?? 'inconnu';
  }

  totalChannels(): number {
    return this.categories.reduce((sum, cat) => sum + cat.channels.length, 0);
  }
}
