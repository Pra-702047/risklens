# Firestore Collection Reference

Firestore is schemaless, so this document is the reference "schema" in place
of the old `schema.sql`. Pydantic doc-schema classes in each module's
`models.py` mirror this shape and are used for validation.

| Collection | Key fields | Notes |
|---|---|---|
| `users` | id, name, phone, role | role: citizen \| officer \| zonal_admin \| super_admin |
| `complaints` | id, ticket_id, user_id, category, lat, lng, status | `evidence` is a subcollection under each complaint doc |
| `complaints/{id}/evidence` | id, type, file_url, captured_at | subcollection |
| `incidents` | id, severity, status, lat, lng, complaint_ids[] | complaint_ids replaces the SQL join table |
| `departments` | id, name, jurisdiction_type | seeded reference data |
| `zones` | id, name, boundary_geojson | GeoJSON polygon replaces PostGIS geometry |
| `wards` | id, zone_id, name, boundary_geojson | |
| `officers` | id, user_id, department_id, zone_id, workload_count | |
| `assignments` | id, incident_id, officer_id, assigned_at, accepted_at | |
| `sla` | id, assignment_id, deadline, warning_at, breached | |
| `escalations` | id, assignment_id, level, escalated_to_officer_id, at | |
| `actions` | id, assignment_id, note, before_photo_url, after_photo_url, at | |
| `resolutions` | id, incident_id, verified_by_user_id, verified_at, method | |
| `feedback` | id, complaint_id, satisfaction, rating, comment | |
| `notifications` | id, user_id, type, payload, sent_at, read_at | |
| `audit_logs` | id, actor_id, action, entity, entity_id, at | |
