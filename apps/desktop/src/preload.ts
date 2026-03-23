import { contextBridge, ipcRenderer } from 'electron';

// API exposée au renderer (Angular) via window.electronAPI
contextBridge.exposeInMainWorld('electronAPI', {
  platform: process.platform,
  versions: {
    node: process.versions.node,
    electron: process.versions.electron,
    chrome: process.versions.chrome,
  },
  // Exemple : envoyer un message au main process
  send: (channel: string, data?: unknown) => {
    const allowedChannels = ['app:minimize', 'app:close'];
    if (allowedChannels.includes(channel)) {
      ipcRenderer.send(channel, data);
    }
  },
});
