---
id: 001
title: JWT Auth Implementation Plan
stage: plan
date: 2026-02-10
surface: agent
model: Qwen
feature: auth-jwt-integration
branch: 001-auth-jwt-integration
user: Hack TODO LIST
command: /sp.plan Create a clear implementation plan for Phase II Todo Web App.
labels: ["authentication", "jwt", "security", "planning"]
links:
  spec: ../specs/001-auth-jwt-integration/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - ../specs/001-auth-jwt-integration/plan.md
  - ../specs/001-auth-jwt-integration/data-model.md
  - ../specs/001-auth-jwt-integration/quickstart.md
  - ../specs/001-auth-jwt-integration/contracts/api-contract.yaml
  - ../specs/001-auth-jwt-integration/checklists/auth-checklist.md
tests:
  - 
---

## Prompt

$ARGUMENTS

Create a clear implementation plan for Phase II Todo Web App.

Base on:
- Finalized data-model.md (specs\001-auth-jwt-integration\data-model.md)
- JWT httpOnly cookie, 15-30 min expiry, shared BETTER_AUTH_SECRET
- Ownership enforcement via JWT user_id
- Monorepo with frontend (Next.js), backend (FastAPI + SQLModel), specs/

Prioritize order:
1. Environment & config setup
2. Better Auth + JWT in frontend
3. JWT middleware in FastAPI backend
4. SQLModel models (User & Todo matching data-model)
5. Protected REST API endpoints with ownership

Output format:
- Milestones (3-5 big phases)
- Numbered task list (10-15 tasks max)
- Dependencies (e.g. Task 4 depends on Task 3)
- Branching suggestion (e.g. feat/phase2-auth)
- First suggested implement command (e.g. /sp.implement @specs/... )

Keep it concise, no code yet – only plan.

## Response snapshot

# Implementation Plan: JWT Authentication Integration for Todo Web App

**Branch**: `001-auth-jwt-integration` | **Date**: 2026-02-10 | **Spec**: [specs/001-auth-jwt-integration/spec.md](../001-auth-jwt-integration/spec.md)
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

## Milestones

### Milestone 1: Foundation Setup
- Set up monorepo structure with frontend and backend applications
- Configure environment variables and shared configuration
- Establish JWT authentication infrastructure

### Milestone 2: Authentication Implementation
- Implement Better Auth with JWT plugin on frontend
- Create JWT middleware for FastAPI backend
- Implement secure token storage and transmission

### Milestone 3: Data Model & API Protection
- Define SQLModel entities matching data requirements
- Create protected API endpoints with ownership enforcement
- Implement rate limiting and security measures

## Task List

1. Set up monorepo structure with frontend (Next.js) and backend (FastAPI) apps
2. Configure shared environment variables including BETTER_AUTH_SECRET
3. Install and configure Better Auth with JWT plugin on frontend
4. Implement JWT storage in httpOnly cookies with 15-30 min expiry
5. Create JWT verification middleware in FastAPI backend
6. Define SQLModel User and Todo entities based on feature requirements
7. Implement API client on frontend to attach Authorization headers
8. Create protected API endpoints with user_id ownership enforcement
9. Implement rate limiting middleware (100 requests per minute)
10. Add password complexity validation (8 chars, mixed case, numbers)
11. Implement email-based password reset functionality
12. Create logout functionality to invalidate/remove JWT tokens
13. Write unit and integration tests for authentication flows
14. Implement error handling for invalid/expired JWT tokens
15. Document API contracts and create quickstart guide

## Dependencies

- Task 3 depends on Task 1 (Better Auth setup requires monorepo structure)
- Task 4 depends on Task 3 (JWT storage requires Better Auth configuration)
- Task 5 depends on Task 2 (JWT middleware needs shared secret)
- Task 6 depends on Task 1 (SQLModel entities require backend structure)
- Task 7 depends on Task 4 (API client needs JWT storage)
- Task 8 depends on Tasks 5 and 6 (protected endpoints need middleware and models)
- Task 9 depends on Task 5 (rate limiting uses middleware pattern)
- Task 12 depends on Task 4 (logout needs JWT storage mechanism)

## Branching Suggestion

Create a feature branch named `feat/phase2-auth` for this implementation.

## First Suggested Implement Command

`/sp.implement @specs/001-auth-jwt-integration/spec.md`

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| External Dependencies | Web application requires Next.js, FastAPI, SQLModel | Original constitution was for different project type | 
| Database Storage | Persistent user data requires database | Memory-only storage unsuitable for authentication |

## Outcome

- ✅ Impact: {{OUTCOME_IMPACT}}
- 🧪 Tests: {{TESTS_SUMMARY}}
- 📁 Files: {{FILES_SUMMARY}}
- 🔁 Next prompts: {{NEXT_PROMPTS}}
- 🧠 Reflection: {{REFLECTION_NOTE}}

## Evaluation notes (flywheel)

- Failure modes observed: {{FAILURE_MODES}}
- Graders run and results (PASS/FAIL): {{GRADER_RESULTS}}
- Prompt variant (if applicable): {{PROMPT_VARIANT_ID}}
- Next experiment (smallest change to try): {{NEXT_EXPERIMENT}}