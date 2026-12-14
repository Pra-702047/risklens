#!/usr/bin/env bash
set -e
cd ../database/seeds
python seed_departments.py
python seed_zones_wards.py
python seed_demo_complaints.py
