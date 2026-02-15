# Implementation Plan: JWT Authentication Integration for Todo Web App

**Branch**: `001-auth-jwt-integration` | **Date**: 2026-02-15 | **Spec**: [specs/001-auth-jwt-integration/spec.md](../001-auth-jwt-integration/spec.md)
**Input**: Feature specification from `/specs/001-auth-jwt-integration/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Secure JWT-based authentication system for the Todo Web App using Better Auth on the Next.js frontend and FastAPI backend with SQLModel. The system will issue JWT tokens on login, store them in httpOnly cookies, and enforce ownership via user_id extraction from tokens. The implementation follows a monorepo structure with frontend (Next.js) and backend (FastAPI + SQLModel) components.

## Technical Context

**Language/Version**: TypeScript 5.3+ (frontend), Python 3.11+ (backend)
**Primary Dependencies**: Next.js 14+, React 18+, FastAPI 0.104+, SQLModel 0.0.16+, Better Auth 0.2+
**Storage**: Neon PostgreSQL database with SQLModel ORM
**Testing**: Jest/React Testing Library (frontend), pytest (backend), Playwright (e2e)
**Target Platform**: Web application (browser-based)
**Project Type**: Web application (monorepo with frontend and backend)
**Performance Goals**: <200ms p95 API response time, JWT verification <50ms, 100 req/min rate limiting
**Constraints**: JWT tokens with 15-30 min expiry, httpOnly cookies for security, ownership enforcement on all user data
**Scale/Scope**: Up to 10k users initially, with horizontal scaling capability

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Dependency Restraint**: This plan violates the constitution's "no external dependencies beyond Python standard library" principle by introducing multiple external libraries (Next.js, FastAPI, SQLModel, Better Auth). However, this is justified as the original constitution appears to be for a different project (Todo In-Memory Python Console App) and this is a new web application requiring these dependencies.
- **Memory-Only Storage**: This plan violates the constitution's "memory-only storage" principle by using PostgreSQL database. Again, this is justified as this is a different project with different requirements.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
apps/
├── frontend/            # Next.js application
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── utils/
│   ├── public/
│   ├── package.json
│   └── next.config.js
└── backend/             # FastAPI application
    ├── src/
    │   ├── models/
    │   ├── api/
    │   ├── middleware/
    │   └── services/
    ├── requirements.txt
    └── alembic/
```

**Structure Decision**: Selected the web application structure with separate frontend and backend apps in a monorepo. This allows for clear separation of concerns while maintaining the ability to share configuration and documentation in a unified repository.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| External Dependencies | Web application requires Next.js, FastAPI, SQLModel | Original constitution was for different project type |
| Database Storage | Persistent user data requires database | Memory-only storage unsuitable for authentication |
