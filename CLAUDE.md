# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a **Speckit-enabled repository** that uses a specification-driven development workflow. The repository currently contains the Speckit framework for managing feature development through structured specifications, planning, and implementation phases. No trading bot implementation exists yet - this is the scaffolding for building it systematically.

## Core Workflow Commands

The repository uses slash commands defined in the `commands/` directory. These commands execute a phased workflow:

### Feature Development Lifecycle

1. **`/speckit.specify <feature description>`** - Create feature specification
   - Generates a new feature branch (format: `###-feature-name`)
   - Creates `specs/###-feature-name/spec.md` from template
   - Captures user stories, acceptance criteria, functional requirements
   - Validates spec quality with automated checklist
   - Resolves clarifications (max 3) before proceeding

2. **`/speckit.clarify`** - Resolve specification ambiguities
   - Reviews existing spec for unclear requirements
   - Presents structured questions with options
   - Updates spec with user decisions

3. **`/speckit.plan`** - Generate implementation plan
   - Runs `.specify/scripts/bash/setup-plan.sh --json`
   - Creates `specs/###-feature-name/plan.md` with tech stack decisions
   - **Phase 0**: Generates `research.md` (technical decisions, dependencies)
   - **Phase 1**: Generates `data-model.md`, `contracts/`, `quickstart.md`
   - Updates agent context via `.specify/scripts/bash/update-agent-context.sh claude`
   - Validates against constitution (if defined)

4. **`/speckit.tasks`** - Generate task breakdown
   - Runs `.specify/scripts/bash/check-prerequisites.sh --json`
   - Creates `specs/###-feature-name/tasks.md`
   - Organizes tasks by user story priority (P1, P2, P3)
   - Each task uses format: `- [ ] [TaskID] [P?] [Story?] Description with file path`
   - Identifies parallel execution opportunities with `[P]` markers
   - Maps tasks to user stories with `[US1]`, `[US2]` labels

5. **`/speckit.implement`** - Execute implementation
   - Validates checklist completion (optional proceed on incomplete)
   - Loads all design artifacts (spec, plan, tasks, data-model, contracts, research)
   - Executes tasks phase-by-phase, respecting dependencies
   - Marks completed tasks with `[X]` in tasks.md
   - Follows TDD if tests are part of task breakdown

### Additional Commands

- **`/speckit.analyze`** - Analyze feature specification quality
- **`/speckit.checklist`** - Generate validation checklists
- **`/speckit.constitution`** - Define/update project governance rules

## Directory Structure

```
.specify/
├── memory/
│   └── constitution.md      # Project governance rules (template)
├── scripts/bash/
│   ├── create-new-feature.sh    # Branch + spec initialization
│   ├── setup-plan.sh            # Planning phase setup
│   ├── check-prerequisites.sh   # Validates workflow state
│   └── update-agent-context.sh  # Manages AI agent context
└── templates/
    ├── spec-template.md         # Feature specification structure
    ├── plan-template.md         # Implementation plan structure
    ├── tasks-template.md        # Task breakdown structure
    ├── checklist-template.md    # Quality validation checklists
    └── agent-file-template.md   # Agent context tracking

specs/                       # Feature specifications (created per feature)
└── ###-feature-name/
    ├── spec.md              # What to build (user-facing)
    ├── plan.md              # How to build (technical)
    ├── tasks.md             # Step-by-step implementation
    ├── research.md          # Technical research findings
    ├── data-model.md        # Entity definitions
    ├── quickstart.md        # Integration scenarios
    ├── contracts/           # API specifications
    └── checklists/          # Quality validation

commands/                    # Slash command definitions
└── speckit.*.md            # Command implementations
```

## Key Script Usage

### Creating a New Feature

```bash
.specify/scripts/bash/create-new-feature.sh --json --short-name "feature-name" "Full feature description"
```

**Output**: `{"BRANCH_NAME":"###-feature-name","SPEC_FILE":"absolute/path","FEATURE_NUM":"###"}`

### Setting Up Planning Phase

```bash
.specify/scripts/bash/setup-plan.sh --json
```

**Output**: Feature context including `FEATURE_SPEC`, `IMPL_PLAN`, `SPECS_DIR`, `BRANCH` paths

### Checking Prerequisites

```bash
.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
```

**Output**: Current feature directory and available documentation files

## Workflow Principles

### Specification Quality

- **Technology-agnostic**: Specs describe WHAT users need, not HOW to implement
- **Testable requirements**: Every requirement must be verifiable
- **Limited clarifications**: Maximum 3 `[NEEDS CLARIFICATION]` markers per spec
- **Prioritized user stories**: P1, P2, P3 ordering enables MVP-first development
- **Independent deliverables**: Each user story should be testable in isolation

### Task Organization

- **User story-centric**: Tasks grouped by the user story they serve
- **Checklist format**: All tasks use strict format with checkbox, ID, labels, file paths
- **Dependency tracking**: Clear phase ordering and parallel opportunities
- **Incremental delivery**: Each phase delivers working, testable functionality

### Constitution Gates

If `.specify/memory/constitution.md` is populated, the workflow validates:
- Library-first architecture (if defined)
- CLI interface requirements (if defined)
- Test-first development (if defined)
- Integration testing standards (if defined)
- Versioning and breaking changes (if defined)

## Important Notes

1. **All script paths must be absolute** - The workflow uses absolute paths exclusively
2. **Branch naming**: Auto-generated as `###-feature-name` where `###` is a zero-padded number
3. **Single feature at a time**: The workflow tracks one active feature per branch
4. **Quote handling in bash**: For arguments with apostrophes, use `'I'\''m Groot'` or double quotes
5. **JSON mode**: All scripts support `--json` flag for machine-readable output
6. **Agent context**: Commands automatically update `.specify/agent-context/` for AI assistants

## Testing

Testing strategy is feature-specific and defined in the specification:
- If TDD is requested: Tests are generated in tasks.md before implementation tasks
- If no testing specified: Implementation tasks only
- Contract tests: Generated from `contracts/` directory when present
- Integration tests: Defined in `quickstart.md` scenarios

## Current State

This repository is initialized with the Speckit framework but contains no feature implementations yet. To begin:

1. Use `/speckit.specify "description"` to create your first feature
2. Follow the workflow through planning and task generation
3. Execute implementation with `/speckit.implement`

The workflow is designed for systematic, specification-driven development with clear quality gates and incremental delivery.

## Active Technologies
- Python 3.11+ (backend services), Node.js 20+ (frontend) + FastAPI 0.104+, NextJS 14+, React 18+, SQLAlchemy, Alembic, psycopg2, axios, tailwindcss (001-project-scaffolding)
- PostgreSQL 16+ (two instances - backend_db, alphas_db) (001-project-scaffolding)

## Recent Changes
- 001-project-scaffolding: Added Python 3.11+ (backend services), Node.js 20+ (frontend) + FastAPI 0.104+, NextJS 14+, React 18+, SQLAlchemy, Alembic, psycopg2, axios, tailwindcss
