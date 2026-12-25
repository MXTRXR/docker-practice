# Сетевой доступ

- Хост -> Nginx: TCP 8080 -> 80, разрешено
- Nginx -> Backend: HTTP 8000, разрешено
- Backend -> PostgreSQL: TCP 5432, разрешено
- Nginx -> PostgreSQL: запрещено
- Frontend-only контейнер -> PostgreSQL: запрещено

Участники сетей:

- frontend_net: Nginx
- backend_net: Nginx, Backend
- database_net: Backend, PostgreSQL
