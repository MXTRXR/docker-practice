# Протокол тестирования

Среда: Windows 11, Docker Desktop.

- `docker compose config`: конфигурация корректна
- `docker compose up -d --build`: все сервисы запущены
- `docker compose ps`: DB, Backend и Nginx имеют статус healthy
- `GET /health`: `status=ok`, `database=ready`
- `GET /items`: данные читаются из PostgreSQL
- `getent hosts backend`: имя Backend разрешается
- TCP-проверка из frontend-only контейнера: соединение с БД запрещено
- Пересоздание БД: записи сохраняются в томе
- Остановка Backend: запрос через Nginx недоступен
- Запуск Backend: запросы восстанавливаются
- Порты: на хост опубликован только `0.0.0.0:8080`
