import { Component, inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { DiscordService, RulesConfig } from '../../core/discord';

@Component({
  selector: 'app-settings',
  imports: [CommonModule, FormsModule],
  templateUrl: './settings.html',
  styleUrl: './settings.scss',
})
export class SettingsComponent implements OnInit {
  private discordService = inject(DiscordService);

  rules: RulesConfig | null = null;
  saving = false;
  saved = false;
  error = false;

  ngOnInit() {
    this.discordService.getRules().subscribe({
      next: (data) => (this.rules = structuredClone(data)),
      error: () => (this.error = true),
    });
  }

  addRule() {
    if (!this.rules) return;
    this.rules.rules.push({
      id: Date.now().toString(),
      emoji: '•',
      title: 'Nouvelle règle',
      description: '',
    });
  }

  removeRule(index: number) {
    this.rules?.rules.splice(index, 1);
  }

  moveRule(index: number, direction: -1 | 1) {
    if (!this.rules) return;
    const target = index + direction;
    if (target < 0 || target >= this.rules.rules.length) return;
    const rules = this.rules.rules;
    [rules[index], rules[target]] = [rules[target], rules[index]];
  }

  save() {
    if (!this.rules) return;
    this.saving = true;
    this.discordService.updateRules(this.rules).subscribe({
      next: () => {
        this.saving = false;
        this.saved = true;
        setTimeout(() => (this.saved = false), 2500);
      },
      error: () => {
        this.saving = false;
        this.error = true;
      },
    });
  }

  trackById(_: number, item: { id: string }) {
    return item.id;
  }
}
