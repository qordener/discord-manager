/** @type {import('electron-builder').Configuration} */
module.exports = {
  appId: 'com.discord-manager.desktop',
  productName: 'Discord Manager',

  directories: {
    buildResources: 'assets',
    output: 'release',
  },

  // Fichiers du process principal compilés
  files: ['dist/**/*'],

  // Inclure le build Angular dans le package
  extraResources: [
    {
      from: '../dashboard/dist/dashboard/browser',
      to: 'app',
      filter: ['**/*'],
    },
  ],

  win: {
    target: [{ target: 'nsis', arch: ['x64'] }],
    icon: 'assets/icon.ico',
  },

  nsis: {
    oneClick: false,
    allowToChangeInstallationDirectory: true,
    installerIcon: 'assets/icon.ico',
    uninstallerIcon: 'assets/icon.ico',
    createDesktopShortcut: true,
    createStartMenuShortcut: true,
    shortcutName: 'Discord Manager',
  },
};
