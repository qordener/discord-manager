import { Component } from '@angular/core';
import { RouterOutlet, RouterLink, RouterLinkActive } from '@angular/router';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, RouterLink, RouterLinkActive],
  templateUrl: './app.html',
  styleUrl: './app.scss',
})
export class App {
  nav = [
    { label: 'Vue d\'ensemble', path: '/overview', icon: '📊' },
    { label: 'Salons', path: '/channels', icon: '📡' },
    { label: 'Commandes', path: '/commands', icon: '⚡' },
    { label: 'Paramètres', path: '/settings', icon: '⚙️' },
  ];
}
