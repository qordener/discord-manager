import { NestFactory } from '@nestjs/core';
import { SwaggerModule, DocumentBuilder } from '@nestjs/swagger';
import { AppModule } from './app.module';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);

  app.enableCors({ origin: 'http://localhost:4200' });

  const config = new DocumentBuilder()
    .setTitle('Discord Manager API')
    .setDescription('API de gestion du bot Discord')
    .setVersion('1.0')
    .build();

  const document = SwaggerModule.createDocument(app, config);
  SwaggerModule.setup('api/docs', app, document);

  await app.listen(process.env.PORT ?? 3000);
  console.log(`API démarrée sur http://localhost:3000`);
  console.log(`Swagger : http://localhost:3000/api/docs`);
}
bootstrap();
