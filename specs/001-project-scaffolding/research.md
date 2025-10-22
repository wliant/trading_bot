# Research & Technical Decisions: Trading Bot Project Scaffolding

**Feature**: 001-project-scaffolding
**Date**: 2025-10-22
**Status**: Complete

## Overview

This document captures technical research and decisions for setting up a multi-service trading bot development environment with Docker Compose orchestration.

## Technology Stack Decisions

### Decision 1: NextJS 14 with App Router

**Rationale**:
- NextJS 14 App Router provides modern React Server Components for optimized rendering
- Built-in API routes enable backend-for-frontend pattern if needed
- Excellent TypeScript support and developer experience
- Hot module replacement works seamlessly in Docker with proper volume mounting

**Alternatives Considered**:
- Create React App: Deprecated, less feature-rich
- Vite + React: Faster builds but less opinionated, requires more configuration
- Remix: More complex for simple dashboard needs

**Implementation Notes**:
- Use `next dev` with `--turbo` flag for faster development
- Mount `src/` and `public/` as volumes for hot reload
- Exclude `node_modules/` and `.next/` from volume mounts for performance

---

### Decision 2: FastAPI for Backend Services

**Rationale**:
- Modern async Python framework with excellent performance
- Automatic OpenAPI/Swagger documentation generation (required by FR-008)
- Type hints and Pydantic validation reduce runtime errors
- SQLAlchemy integration for ORM-based database access
- Uvicorn ASGI server with auto-reload for development

**Alternatives Considered**:
- Django: Too heavyweight for API-only services
- Flask: Lacks async support and modern tooling
- Express.js: Would require different language for backend

**Implementation Notes**:
- Use `uvicorn main:app --reload --host 0.0.0.0` for development
- Mount source directory for hot reload
- Configure CORS for frontend communication

---

### Decision 3: PostgreSQL 16

**Rationale**:
- Industry-standard RDBMS with excellent Python/Node.js support
- JSONB support for flexible schema evolution
- Robust transaction support for trading operations
- Well-supported in Docker with official images

**Alternatives Considered**:
- MySQL: Less robust JSONB support
- MongoDB: Not ideal for transactional trading data
- SQLite: Not suitable for multi-service architecture

**Implementation Notes**:
- Use separate database instances for backend and bot_alphas isolation
- Named volumes for data persistence across container restarts
- Health checks via `pg_isready` command

---

### Decision 4: Docker Compose for Development

**Rationale**:
- Single command startup meets FR-006 requirement
- Service networking and dependency management built-in
- Volume management for hot reload and data persistence
- Environment variable management via .env files

**Alternatives Considered**:
- Kubernetes: Overkill for local development
- Manual Docker commands: Error-prone, not reproducible
- Docker Swarm: Less popular, limited ecosystem

**Implementation Notes**:
- Use `depends_on` with health checks for startup ordering
- Create custom network for inter-service communication
- Use service names as hostnames (e.g., `http://backend:8000`)

---

### Decision 5: Alembic for Database Migrations

**Rationale**:
- Standard migration tool for SQLAlchemy
- Version-controlled schema evolution
- Auto-generation from SQLAlchemy models
- Supports both online and offline migrations

**Alternatives Considered**:
- Raw SQL scripts: Manual, error-prone
- Django migrations: Not compatible with FastAPI
- SQLAlchemy-Migrate: Deprecated

**Implementation Notes**:
- Run migrations automatically in Dockerfile entrypoint
- Use `alembic upgrade head` on container startup
- Store migration files in version control

---

## Development Workflow Decisions

### Decision 6: Hot Reload Configuration

**Decision**: Use bind mounts for source code with exclusions for build artifacts

**Implementation**:
- **Frontend**: Mount `./frontend/src` and `./frontend/public`, exclude `node_modules/`, `.next/`
- **Backend**: Mount `./backend/src`, exclude `__pycache__/`, `.pytest_cache/`
- **Bot Alphas**: Mount `./bot_alphas/src`, exclude `__pycache__/`, `.pytest_cache/`

**Rationale**: Maximizes development speed while avoiding performance issues from syncing large directories

---

### Decision 7: Port Allocation

**Decision**:
- Frontend: 3000 (standard NextJS)
- Backend: 8000 (FastAPI default)
- Bot Alphas: 8080 (alternate port to avoid conflict)
- PostgreSQL Backend: 5432 (exposed for debugging)
- PostgreSQL Alphas: 5433 (alternate port to avoid conflict)

**Rationale**: Uses framework defaults where possible, increments ports to avoid conflicts

---

### Decision 8: Environment Variable Management

**Decision**: Use `.env` file with docker-compose.yml, provide `.env.example` template

**Variables Required**:
```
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

# Service URLs
BACKEND_URL=http://backend:8000
ALPHAS_URL=http://bot_alphas:8080
FRONTEND_URL=http://localhost:3000

# Development
NODE_ENV=development
PYTHONUNBUFFERED=1
```

**Rationale**: Centralized configuration, easy to override, keeps secrets out of code

---

## Service Communication Patterns

### Decision 9: REST API for Inter-Service Communication

**Decision**: Use HTTP/REST with JSON payloads for all service-to-service communication

**Rationale**:
- Simple and well-understood
- Easy to debug with curl/Postman
- Automatic documentation via OpenAPI
- Sufficient performance for development environment

**Alternatives Considered**:
- gRPC: Added complexity, harder to debug
- GraphQL: Overkill for simple CRUD operations
- Message queues: Not needed for synchronous operations

**Implementation Pattern**:
```
Frontend (NextJS) → Backend (FastAPI) → Bot Alphas (FastAPI)
                         ↓                      ↓
                  PostgreSQL Backend    PostgreSQL Alphas
```

---

## Health Check Strategy

### Decision 10: Implement Health Endpoints

**Decision**: Each service exposes `/health` endpoint returning 200 OK with service status

**Implementation**:
- **Backend**: Check database connectivity, return `{"status": "healthy", "database": "connected"}`
- **Bot Alphas**: Check database connectivity, return `{"status": "healthy", "database": "connected"}`
- **Frontend**: Simple 200 OK response (or Next.js API route checking backend)
- **PostgreSQL**: Use `pg_isready` command in Docker healthcheck

**Rationale**: Enables Docker Compose `depends_on` health checks and troubleshooting

---

## Development Best Practices

### Decision 11: Multi-Stage Dockerfiles

**Decision**: Use multi-stage builds with development and production stages

**Benefits**:
- Smaller production images
- Faster development rebuilds
- Shared base layers

**Development Stage Features**:
- Install dev dependencies
- Don't optimize for size
- Enable hot reload
- Include debugging tools

---

### Decision 12: Volume Strategy

**Decision**:
- **Named volumes** for database data (persistence required)
- **Bind mounts** for source code (hot reload required)
- **No volumes** for node_modules, build artifacts (performance)

**Rationale**: Balances data persistence, development speed, and container performance

---

## Open Questions Resolved

### Q1: Should we use a monorepo or separate repos?
**Answer**: Monorepo (single repository with multiple services)
**Rationale**: Simpler for scaffolding, easier to version together, better for Docker Compose

### Q2: How to handle database initialization?
**Answer**: Run migrations automatically on container startup via entrypoint script
**Rationale**: Ensures database schema is always up-to-date, no manual steps

### Q3: Should services share code/libraries?
**Answer**: No shared code in initial scaffolding
**Rationale**: Keeps services truly independent, avoids coupling, easier to extract later

### Q4: TypeScript for frontend?
**Answer**: Yes, NextJS with TypeScript
**Rationale**: Better developer experience, catches errors early, standard in modern React

### Q5: CORS configuration?
**Answer**: Backend/Alphas allow requests from `http://localhost:3000` in development
**Rationale**: Enables frontend-backend communication while maintaining security awareness

---

## Implementation Dependencies

### Build Order
1. Create directory structure
2. Initialize each service (package.json, requirements.txt, etc.)
3. Create Dockerfiles for each service
4. Create docker-compose.yml
5. Create .env.example
6. Test startup and health checks

### Critical Path
- PostgreSQL databases must be healthy before applications start
- Backend must be healthy before frontend can fully function
- All services must be healthy for full system test

---

## Success Metrics Validation

Based on success criteria from spec.md:

- **SC-001** (60s startup): Docker Compose with health checks ensures orderly startup
- **SC-002** (5s health check): `/health` endpoints with database connectivity checks
- **SC-003** (3s frontend load): NextJS optimizations + proper Docker configuration
- **SC-004** (API docs): FastAPI auto-generates Swagger UI at `/docs`
- **SC-005** (DB connections): Alembic migrations validate connectivity
- **SC-006** (100ms inter-service): Docker internal network provides low latency
- **SC-007** (hot reload): Bind mounts + framework watchers
- **SC-008** (data persistence): Named volumes for PostgreSQL data
