#!/usr/bin/env bash
set -e
echo "Setting up RiskLens local dev environment..."
cp -n ../.env.example ../.env || true
cd ../backend && pip install -r requirements.txt
cd ../ai && pip install -r requirements.txt
cd ../frontend && npm install
echo "Done. Add firebase-service-account.json at the project root, then run docker-compose up."
