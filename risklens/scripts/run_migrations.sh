#!/usr/bin/env bash
# Firestore has no schema migrations -- this script deploys Firestore
# Security Rules and composite indexes instead (replaces `alembic upgrade`).
set -e
firebase deploy --only firestore:rules,firestore:indexes
