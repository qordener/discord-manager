import { Routes } from '@angular/router';

export const routes: Routes = [
  { path: '', redirectTo: 'overview', pathMatch: 'full' },
  {
    path: 'overview',
    loadComponent: () => import('./features/overview/overview').then(m => m.OverviewComponent),
  },
  {
    path: 'commands',
    loadComponent: () => import('./features/commands/commands').then(m => m.CommandsComponent),
  },
  {
    path: 'settings',
    loadComponent: () => import('./features/settings/settings').then(m => m.SettingsComponent),
  },
  {
    path: 'channels',
    loadComponent: () => import('./features/channels/channels').then(m => m.ChannelsComponent),
  },
];
