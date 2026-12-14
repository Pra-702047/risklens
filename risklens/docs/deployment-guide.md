# Deployment Guide

## Local development
```bash
cp .env.example .env
# Add your firebase-service-account.json at the project root (gitignored)
docker-compose up --build
```

For fully offline dev without touching a live Firebase project, run the
Firebase Emulator Suite instead:
```bash
firebase emulators:start --only firestore,auth,storage
```
and point `FIREBASE_CREDENTIALS_PATH`/project settings at the emulator.

## Staging/production
```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up --build
```
nginx (`deployment/nginx/nginx.conf`) terminates TLS and proxies to
`frontend`/`backend`. Firestore itself is managed by Firebase directly --
no database container to deploy.

**No real pilot deployment target exists yet** -- this section describes
the deployment mechanics only; an actual NMC/Nagpur Police pilot requires
a separate data-sharing/MoU discussion (see the earlier Nagpur Deployment
Strategy analysis).
