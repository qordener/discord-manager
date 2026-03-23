import { Controller, Get, Post, Put, Body } from '@nestjs/common';
import { ApiTags, ApiOperation } from '@nestjs/swagger';
import { DiscordService } from './discord.service';

@ApiTags('discord')
@Controller('discord')
export class DiscordController {
  constructor(private readonly discordService: DiscordService) {}

  @Get('config')
  @ApiOperation({ summary: 'Récupère la configuration du bot' })
  getConfig() {
    return this.discordService.getConfig();
  }

  @Post('logs')
  @ApiOperation({ summary: 'Enregistre un log de commande' })
  logCommand(@Body() body: { userId: string; command: string; guildId: string }) {
    return this.discordService.logCommand(body);
  }

  @Get('logs')
  @ApiOperation({ summary: 'Récupère les derniers logs' })
  getLogs() {
    return this.discordService.getLogs();
  }

  @Get('channels')
  @ApiOperation({ summary: 'Récupère les salons du serveur groupés par catégorie' })
  getChannels() {
    return this.discordService.getChannels();
  }

  @Get('rules')
  @ApiOperation({ summary: 'Récupère le règlement du serveur' })
  getRules() {
    return this.discordService.getRules();
  }

  @Put('rules')
  @ApiOperation({ summary: 'Met à jour le règlement du serveur' })
  updateRules(@Body() body: any) {
    return this.discordService.updateRules(body);
  }
}
