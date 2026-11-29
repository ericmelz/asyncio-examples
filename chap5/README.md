# Asyncio - Batteries Included

See <https://www.youtube.com/watch?v=SyiTd4rLb2s>

Create the database using
```bash
docker run -d --name pg-play \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=play \
  -p 127.0.0.1:5433:5432 \
  -v pg-play-data:/var/lib/postgresql/data \
  postgres:17
```