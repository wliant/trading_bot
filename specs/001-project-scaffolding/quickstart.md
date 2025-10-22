# Quickstart Guide: Trading Bot Project Scaffolding

**Feature**: 001-project-scaffolding
**Date**: 2025-10-22
**Purpose**: Integration scenarios and testing guide for the multi-service trading bot platform

## Prerequisites

- Docker 24.0+ installed and running
- Docker Compose 2.20+ installed
- At least 4GB RAM available
- Ports 3000, 8000, 8080, 5432, 5433 available

## Quick Start

### 1. Clone and Start

```bash
# Clone the repository (if not already done)
git clone <repository-url>
cd trading_bot

# Copy environment template
cp .env.example .env

# Start all services
docker compose up
```

**Expected Output**:
```
✓ postgres_backend started (healthy)
✓ postgres_alphas started (healthy)
✓ backend started (healthy)
✓ bot_alphas started (healthy)
✓ frontend started
```

**Timeline**: All services should be healthy within 60 seconds.

### 2. Verify Services

Open your browser and verify:

- **Frontend**: http://localhost:3000 - Should show trading bot dashboard
- **Backend API Docs**: http://localhost:8000/docs - Swagger UI
- **Alphas API Docs**: http://localhost:8080/docs - Swagger UI

### 3. Test Health Endpoints

```bash
# Backend health
curl http://localhost:8000/health

# Expected response:
# {"status":"healthy","database":"connected","timestamp":"2025-10-22T10:30:00Z"}

# Alphas health
curl http://localhost:8080/health

# Expected response:
# {"status":"healthy","service":"bot_alphas","database":"connected","timestamp":"2025-10-22T10:30:00Z"}
```

### 4. Test Bot Control

```bash
# Get current bot status
curl http://localhost:8000/api/bot/status

# Expected response:
# {"id":1,"is_active":false,"last_toggled_at":null,"updated_at":"2025-10-22T10:30:00Z"}

# Turn bot ON
curl -X POST http://localhost:8000/api/bot/status \
  -H "Content-Type: application/json" \
  -d '{"is_active": true}'

# Expected response:
# {"id":1,"is_active":true,"last_toggled_at":"2025-10-22T10:31:00Z","updated_at":"2025-10-22T10:31:00Z"}

# Turn bot OFF
curl -X POST http://localhost:8000/api/bot/status \
  -H "Content-Type: application/json" \
  -d '{"is_active": false}'
```

### 5. Stop Services

```bash
# Stop and remove containers (preserves data)
docker compose down

# Stop and remove containers + volumes (removes all data)
docker compose down -v
```

---

## Integration Scenarios

### Scenario 1: Full System Startup

**Purpose**: Verify all services start successfully and can communicate

**Steps**:
1. Run `docker compose up`
2. Wait for health checks to pass
3. Verify all 5 containers are running: `docker compose ps`
4. Check logs for errors: `docker compose logs`

**Success Criteria**:
- All services show `healthy` status
- No error messages in logs
- All services start within 60 seconds

---

### Scenario 2: Frontend → Backend Communication

**Purpose**: Verify NextJS can call FastAPI backend

**Steps**:
1. Ensure all services are running
2. Open browser to http://localhost:3000
3. Open browser DevTools Network tab
4. Interact with dashboard controls (turn bot on/off)
5. Observe API calls to http://localhost:8000

**Success Criteria**:
- API calls return 200 status
- Bot status updates reflected in UI
- No CORS errors in console

---

### Scenario 3: Backend → Alphas Service Communication

**Purpose**: Verify FastAPI backend can call bot_alphas service

**Steps**:
1. Ensure all services are running
2. Call backend's alphas health proxy:
   ```bash
   curl http://localhost:8000/api/alphas/health
   ```

**Success Criteria**:
- Backend successfully proxies request to alphas service
- Response includes alphas health status
- Response time < 100ms

---

### Scenario 4: Database Persistence

**Purpose**: Verify data persists across container restarts

**Steps**:
1. Start services: `docker compose up -d`
2. Toggle bot status to ON:
   ```bash
   curl -X POST http://localhost:8000/api/bot/status \
     -H "Content-Type: application/json" \
     -d '{"is_active": true}'
   ```
3. Stop containers: `docker compose down`
4. Restart containers: `docker compose up -d`
5. Check bot status:
   ```bash
   curl http://localhost:8000/api/bot/status
   ```

**Success Criteria**:
- Bot status remains `true` after restart
- `last_toggled_at` timestamp preserved
- No data loss

---

### Scenario 5: Hot Reload - Frontend

**Purpose**: Verify frontend hot reload works in Docker

**Steps**:
1. Start services: `docker compose up`
2. Open http://localhost:3000 in browser
3. Edit `frontend/src/app/page.tsx`
4. Change title text
5. Save file
6. Observe browser

**Success Criteria**:
- Browser auto-refreshes (or hot reloads)
- Changes appear within 3 seconds
- No manual container restart needed

---

### Scenario 6: Hot Reload - Backend

**Purpose**: Verify backend hot reload works in Docker

**Steps**:
1. Start services: `docker compose up`
2. Edit `backend/src/main.py`
3. Add new endpoint or modify existing
4. Save file
5. Wait for uvicorn restart message in logs
6. Test endpoint with curl

**Success Criteria**:
- Uvicorn detects file change and restarts
- New code active within 5 seconds
- No manual container restart needed

---

### Scenario 7: Database Migration

**Purpose**: Verify Alembic migrations run on startup

**Steps**:
1. Stop all containers: `docker compose down -v`
2. Create new migration file (or use initial migration)
3. Start services: `docker compose up`
4. Check backend logs for migration messages
5. Connect to database and verify schema:
   ```bash
   docker compose exec postgres_backend psql -U postgres -d trading_bot -c "\dt"
   ```

**Success Criteria**:
- Migrations run automatically on startup
- Tables created successfully
- No migration errors in logs

---

### Scenario 8: Service Isolation

**Purpose**: Verify services can operate independently

**Steps**:
1. Stop alphas service: `docker compose stop bot_alphas`
2. Verify backend still responds to health checks
3. Verify frontend still loads
4. Restart alphas: `docker compose start bot_alphas`
5. Verify full functionality restored

**Success Criteria**:
- Backend and frontend continue operating
- Graceful degradation when alphas unavailable
- Clean reconnection when alphas returns

---

### Scenario 9: Port Conflict Handling

**Purpose**: Verify system handles port conflicts gracefully

**Steps**:
1. Start another process on port 3000
2. Attempt `docker compose up`
3. Observe error messages

**Success Criteria**:
- Clear error message about port conflict
- Service fails to start (doesn't silently fail)
- Other services don't start due to dependency

---

### Scenario 10: API Documentation Access

**Purpose**: Verify OpenAPI documentation is accessible

**Steps**:
1. Open http://localhost:8000/docs
2. Verify Swagger UI loads
3. Test "Try it out" feature on `/health` endpoint
4. Repeat for http://localhost:8080/docs

**Success Criteria**:
- Swagger UI loads successfully
- All endpoints documented
- Interactive testing works

---

## Development Workflow

### Daily Development Flow

```bash
# Start all services
docker compose up

# In another terminal, watch logs
docker compose logs -f backend

# Make code changes (hot reload handles updates)

# Run tests (once implemented)
docker compose exec backend pytest
docker compose exec frontend npm test

# Stop services
docker compose down
```

### Debugging

```bash
# View logs for specific service
docker compose logs -f backend

# Execute command in running container
docker compose exec backend bash

# Check database
docker compose exec postgres_backend psql -U postgres -d trading_bot

# Restart single service
docker compose restart backend
```

### Clean Reset

```bash
# Remove everything and start fresh
docker compose down -v
docker compose up --build
```

---

## Troubleshooting

### Services Won't Start

**Symptoms**: Containers exit immediately or show unhealthy status

**Solutions**:
1. Check logs: `docker compose logs`
2. Verify ports are available: `lsof -i :3000,8000,8080,5432,5433`
3. Ensure Docker has sufficient resources (4GB+ RAM)
4. Try clean rebuild: `docker compose down -v && docker compose up --build`

### Database Connection Errors

**Symptoms**: Backend/Alphas can't connect to PostgreSQL

**Solutions**:
1. Verify database containers are healthy: `docker compose ps`
2. Check environment variables in `.env`
3. Wait longer for databases to initialize (first startup takes longer)
4. Check database logs: `docker compose logs postgres_backend`

### Hot Reload Not Working

**Symptoms**: Code changes don't appear without restart

**Solutions**:
1. Verify volume mounts in docker-compose.yml
2. Check that files are in mounted directories
3. Look for watchers disabled in logs
4. Try manual restart: `docker compose restart <service>`

### CORS Errors

**Symptoms**: Frontend can't call backend APIs

**Solutions**:
1. Verify CORS middleware in backend
2. Check frontend is calling correct URL (localhost:8000, not backend:8000)
3. Inspect browser network tab for exact error
4. Ensure backend allows origin http://localhost:3000

---

## Environment Variables Reference

See `.env.example` for all required variables:

```bash
# Database - Backend
POSTGRES_BACKEND_HOST=postgres_backend
POSTGRES_BACKEND_PORT=5432
POSTGRES_BACKEND_DB=trading_bot
POSTGRES_BACKEND_USER=postgres
POSTGRES_BACKEND_PASSWORD=devpassword

# Database - Alphas
POSTGRES_ALPHAS_HOST=postgres_alphas
POSTGRES_ALPHAS_PORT=5432
POSTGRES_ALPHAS_DB=bot_alphas
POSTGRES_ALPHAS_USER=postgres
POSTGRES_ALPHAS_PASSWORD=devpassword

# Service URLs (internal Docker network)
BACKEND_URL=http://backend:8000
ALPHAS_URL=http://bot_alphas:8080
FRONTEND_URL=http://localhost:3000

# Development flags
NODE_ENV=development
PYTHONUNBUFFERED=1
```

---

## Performance Expectations

Based on success criteria from spec.md:

| Metric | Target | Measurement |
|--------|--------|-------------|
| System startup time | < 60s | Time from `docker compose up` to all healthy |
| Health endpoint response | < 5s | Time to first successful `/health` call |
| Frontend load time | < 3s | Time to interactive in browser |
| Inter-service latency | < 100ms | Backend → Alphas API call latency |
| Hot reload time | < 5s | Time from file save to change active |

---

## Next Steps

After verifying scaffolding works:

1. Run `/speckit.tasks` to generate implementation task breakdown
2. Execute tasks via `/speckit.implement`
3. Add actual trading logic to bot_alphas service
4. Implement dashboard UI components
5. Add authentication and authorization
6. Implement production deployment configurations
