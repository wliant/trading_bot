# Data Model: Trading Bot Project Scaffolding

**Feature**: 001-project-scaffolding
**Date**: 2025-10-22
**Status**: Draft

## Overview

This document defines the initial data entities for the trading bot scaffolding. Since this is infrastructure scaffolding, the data model is minimal and focuses on demonstrating database connectivity and basic service functionality.

## Backend Database (PostgreSQL - backend_db)

### Entity: BotStatus

**Purpose**: Track the on/off state of the trading bot and related metadata

**Attributes**:
- `id` (integer, primary key): Unique identifier
- `is_active` (boolean, not null, default: false): Whether the bot is currently running
- `last_toggled_at` (timestamp, nullable): When the bot was last turned on/off
- `created_at` (timestamp, not null): When this record was created
- `updated_at` (timestamp, not null): When this record was last updated

**Validation Rules**:
- Only one BotStatus record should exist (singleton pattern)
- `is_active` must be either true or false
- `updated_at` must be >= `created_at`

**State Transitions**:
```
Initial → is_active: false
false → true (bot turned on)
true → false (bot turned off)
```

**Relationships**: None (standalone entity)

---

### Entity: SystemLog (Optional for scaffolding)

**Purpose**: Demonstrate logging capability and database writes

**Attributes**:
- `id` (integer, primary key): Unique identifier
- `level` (string, not null): Log level (INFO, WARNING, ERROR)
- `message` (text, not null): Log message content
- `service` (string, not null): Which service generated the log (frontend, backend, alphas)
- `created_at` (timestamp, not null): When the log entry was created

**Validation Rules**:
- `level` must be one of: INFO, WARNING, ERROR
- `message` cannot be empty
- `service` cannot be empty

**Relationships**: None

---

## Bot Alphas Database (PostgreSQL - alphas_db)

### Entity: AlphaStatus

**Purpose**: Track the health and status of the bot_alphas service

**Attributes**:
- `id` (integer, primary key): Unique identifier
- `service_name` (string, not null, default: "bot_alphas"): Service identifier
- `is_healthy` (boolean, not null, default: true): Health status
- `last_health_check` (timestamp, not null): Last health check timestamp
- `created_at` (timestamp, not null): When this record was created
- `updated_at` (timestamp, not null): When this record was last updated

**Validation Rules**:
- Only one AlphaStatus record should exist (singleton pattern)
- `is_healthy` must be either true or false
- `last_health_check` should be updated on every health check

**Relationships**: None

---

### Entity: AlphaConfig (Optional for scaffolding)

**Purpose**: Demonstrate configuration storage for trading strategies

**Attributes**:
- `id` (integer, primary key): Unique identifier
- `config_key` (string, not null, unique): Configuration parameter name
- `config_value` (text, not null): Configuration parameter value (JSON string)
- `created_at` (timestamp, not null): When this config was created
- `updated_at` (timestamp, not null): When this config was last updated

**Validation Rules**:
- `config_key` must be unique
- `config_value` must be valid JSON

**Relationships**: None

---

## Entity Relationship Diagram

```
Backend Database (backend_db)
┌─────────────────────┐     ┌─────────────────────┐
│    BotStatus        │     │    SystemLog        │
├─────────────────────┤     ├─────────────────────┤
│ id (PK)             │     │ id (PK)             │
│ is_active           │     │ level               │
│ last_toggled_at     │     │ message             │
│ created_at          │     │ service             │
│ updated_at          │     │ created_at          │
└─────────────────────┘     └─────────────────────┘
      (singleton)              (append-only log)


Alphas Database (alphas_db)
┌─────────────────────┐     ┌─────────────────────┐
│   AlphaStatus       │     │   AlphaConfig       │
├─────────────────────┤     ├─────────────────────┤
│ id (PK)             │     │ id (PK)             │
│ service_name        │     │ config_key (unique) │
│ is_healthy          │     │ config_value (JSON) │
│ last_health_check   │     │ created_at          │
│ created_at          │     │ updated_at          │
│ updated_at          │     └─────────────────────┘
└─────────────────────┘
    (singleton)
```

## Database Initialization

### Backend Database Initialization

```sql
-- Run on first startup via Alembic migration

CREATE TABLE bot_status (
    id SERIAL PRIMARY KEY,
    is_active BOOLEAN NOT NULL DEFAULT FALSE,
    last_toggled_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Insert singleton record
INSERT INTO bot_status (is_active) VALUES (false);

CREATE TABLE system_log (
    id SERIAL PRIMARY KEY,
    level VARCHAR(20) NOT NULL,
    message TEXT NOT NULL,
    service VARCHAR(50) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Index for querying recent logs
CREATE INDEX idx_system_log_created_at ON system_log(created_at DESC);
```

### Alphas Database Initialization

```sql
-- Run on first startup via Alembic migration

CREATE TABLE alpha_status (
    id SERIAL PRIMARY KEY,
    service_name VARCHAR(100) NOT NULL DEFAULT 'bot_alphas',
    is_healthy BOOLEAN NOT NULL DEFAULT TRUE,
    last_health_check TIMESTAMP NOT NULL DEFAULT NOW(),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Insert singleton record
INSERT INTO alpha_status (service_name) VALUES ('bot_alphas');

CREATE TABLE alpha_config (
    id SERIAL PRIMARY KEY,
    config_key VARCHAR(100) NOT NULL UNIQUE,
    config_value TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Index for fast config lookup
CREATE UNIQUE INDEX idx_alpha_config_key ON alpha_config(config_key);
```

## SQLAlchemy Model Mapping

### Backend Models (backend/src/models/)

```python
# bot_status.py
from sqlalchemy import Column, Integer, Boolean, DateTime
from .base import Base

class BotStatus(Base):
    __tablename__ = "bot_status"

    id = Column(Integer, primary_key=True)
    is_active = Column(Boolean, nullable=False, default=False)
    last_toggled_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)

# system_log.py
from sqlalchemy import Column, Integer, String, Text, DateTime
from .base import Base

class SystemLog(Base):
    __tablename__ = "system_log"

    id = Column(Integer, primary_key=True)
    level = Column(String(20), nullable=False)
    message = Column(Text, nullable=False)
    service = Column(String(50), nullable=False)
    created_at = Column(DateTime, nullable=False)
```

### Bot Alphas Models (bot_alphas/src/models/)

```python
# alpha_status.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from .base import Base

class AlphaStatus(Base):
    __tablename__ = "alpha_status"

    id = Column(Integer, primary_key=True)
    service_name = Column(String(100), nullable=False, default="bot_alphas")
    is_healthy = Column(Boolean, nullable=False, default=True)
    last_health_check = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)

# alpha_config.py
from sqlalchemy import Column, Integer, String, Text, DateTime
from .base import Base

class AlphaConfig(Base):
    __tablename__ = "alpha_config"

    id = Column(Integer, primary_key=True)
    config_key = Column(String(100), nullable=False, unique=True)
    config_value = Column(Text, nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
```

## Migration Strategy

1. **Initial Migration**: Create tables and singleton records on first container startup
2. **Idempotent Migrations**: Alembic migrations check for existing tables before creation
3. **Data Seeding**: Singleton records (BotStatus, AlphaStatus) inserted if not exists
4. **Development Reset**: `docker compose down -v` removes volumes and allows clean restart

## Notes

- **Singleton Pattern**: BotStatus and AlphaStatus use singleton pattern (single row) for simplicity
- **Minimal Schema**: This scaffolding focuses on demonstrating connectivity, not comprehensive data modeling
- **Future Expansion**: Additional entities (trades, strategies, users) will be added in feature-specific branches
- **No Foreign Keys**: Services are independent; no cross-database relationships
- **Timestamps**: All entities track creation and update times for auditing
