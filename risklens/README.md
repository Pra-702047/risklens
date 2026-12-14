# RiskLens — AI-Powered Civic Incident Intelligence & Resolution Platform

Nagpur pilot: citizen traffic/civic grievance reporting with AI classification,
duplicate clustering, severity scoring, department routing, SLA tracking,
and a live risk heatmap for authorities.

## Structure
- `frontend/` — Next.js app (citizen, officer, admin experiences)
- `backend/` — FastAPI app, organized by domain module
- `ai/` — classification, duplicate detection, severity scoring (LLM-based at MVP)
- `database/` — migrations + seed data (Nagpur zones/wards, demo complaints)
- `docs/` — architecture, API reference, demo script
- `deployment/` — Docker, nginx, CI config

## Quick start (dev)
```bash
cp .env.example .env
docker-compose up --build
```

See `docs/demo-script.md` for the hackathon demo walkthrough and
`docs/architecture.md` for the full system design rationale.
