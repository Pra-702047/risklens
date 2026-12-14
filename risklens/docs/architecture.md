# RiskLens Architecture

See the full architecture rationale in the project's earlier analysis
document (shared separately in the hackathon prep thread) -- this file
is the in-repo pointer/summary.

**Key change from the original design:** the database layer uses
**Firebase Firestore** instead of PostgreSQL/PostGIS. This affects:
- No SQL migrations -- see `database/firestore.rules` and
  `database/firestore-schema-reference.md` instead of `schema.sql`/Alembic.
- No server-side JOINs or GROUP BY -- aggregation queries in
  `backend/app/modules/analytics/service.py` fetch documents and
  aggregate in Python, which is fine at MVP/hackathon data volume.
- Geospatial zone lookup uses `shapely` point-in-polygon over GeoJSON
  boundaries stored on each zone/ward document, replacing PostGIS.
- Firestore Security Rules (`database/firestore.rules`) provide a second
  layer of access control for any future direct-client access, on top of
  the backend's own RBAC middleware.
