# Trading Bot Platform

A multi-service trading bot platform with containerized development environment.

## Architecture

- **Frontend**: NextJS 14 + React + TypeScript dashboard
- **Backend**: FastAPI orchestration service with PostgreSQL
- **Bot Alphas**: Independent trading logic service with PostgreSQL
- **Databases**: Two PostgreSQL 16 instances for service isolation

## Quick Start

### Prerequisites

- Docker 24.0+ and Docker Compose 2.20+
- 4GB+ RAM available
- Ports 3000, 8000, 8080, 5432, 5433 available

### Setup

```bash
# Clone the repository
git clone <repository-url>
cd trading_bot

# Copy environment template
cp .env.example .env

# Start all services
docker compose up
```

All services should be healthy within 60 seconds.

### Verify Services

- **Frontend Dashboard**: http://localhost:3000
- **Backend API Docs**: http://localhost:8000/docs
- **Bot Alphas API Docs**: http://localhost:8080/docs

### Health Checks

```bash
# Backend health
curl http://localhost:8000/health

# Alphas health
curl http://localhost:8080/health
```

## Development

### Project Structure

```
frontend/          # NextJS 14 application
backend/           # FastAPI backend service
bot_alphas/        # FastAPI trading service
docker-compose.yml # Development orchestration
.env.example       # Environment template
```

### Hot Reload

All services support hot reload in development:
- **Frontend**: Edit `frontend/src/` files, browser auto-refreshes
- **Backend**: Edit `backend/src/` files, uvicorn auto-restarts
- **Bot Alphas**: Edit `bot_alphas/src/` files, uvicorn auto-restarts

### Stop Services

```bash
# Stop and remove containers (preserves data)
docker compose down

# Stop and remove containers + volumes (removes all data)
docker compose down -v
```

## API Documentation

Once services are running:

- Backend API: http://localhost:8000/docs (Swagger UI)
- Bot Alphas API: http://localhost:8080/docs (Swagger UI)

## Troubleshooting

### Services Won't Start

```bash
# Check logs
docker compose logs

# Verify ports available
lsof -i :3000,8000,8080,5432,5433

# Clean rebuild
docker compose down -v
docker compose up --build
```

### Database Connection Errors

```bash
# Check database logs
docker compose logs postgres_backend
docker compose logs postgres_alphas

# Verify database health
docker compose ps
```

## Documentation

- Specification: `specs/001-project-scaffolding/spec.md`
- Implementation Plan: `specs/001-project-scaffolding/plan.md`
- API Contracts: `specs/001-project-scaffolding/contracts/`
- Quickstart Guide: `specs/001-project-scaffolding/quickstart.md`

## License

[Your License Here]
