# Изолированная Docker-инфраструктура

Проект содержит Nginx, Backend API на FastAPI и PostgreSQL.

Сети:

- frontend_net: Nginx
- backend_net: Nginx и Backend
- database_net: Backend и PostgreSQL

## Запуск

```powershell
docker compose config
docker compose up -d --build
docker compose ps
```

Nginx доступен по адресу `http://localhost:8080`.

## Проверка

```powershell
curl.exe http://localhost:8080/health
curl.exe http://localhost:8080/items
docker compose exec nginx getent hosts backend
```

Порт 8080 опубликован только для Nginx. Backend и PostgreSQL доступны только внутри Docker-сетей.

## Изоляция БД

```powershell
docker run --rm --network docker-isolated-infrastructure_frontend_net alpine:3.20 sh -c "wget -q -T 2 -O- http://db:5432 || exit 1"
```

Команда должна завершиться ошибкой.

## Сохранение данных

```powershell
docker compose exec db psql -U practice -d practice -c "INSERT INTO items (name) VALUES ('Test item');"
docker compose up -d --force-recreate db
curl.exe http://localhost:8080/items
```

Том PostgreSQL сохраняется после пересоздания контейнера.

## Остановка

```powershell
docker compose down
```

Для удаления данных вместе с томом используйте `docker compose down -v`.
