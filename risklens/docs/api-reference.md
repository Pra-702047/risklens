# API Reference

See `backend/app/modules/*/routes.py` for the source of truth -- each
module's routes are self-contained. Representative endpoints:

- `POST /auth/login`, `POST /auth/verify-otp` -- phone-OTP auth
- `POST /complaints`, `GET /complaints`, `GET /complaints/{id}` -- citizen reporting
- `POST /complaints/{id}/feedback` -- post-resolution feedback
- `GET /incidents` -- authority queue (filter by status/priority)
- `POST /assignments/{id}/accept` -- officer accepts task
- `POST /incidents/{id}/action`, `POST /incidents/{id}/resolve` -- field actions
- `GET /analytics/summary`, `GET /analytics/heatmap` -- dashboard data

Auth: Bearer JWT in the `Authorization` header, issued by `/auth/verify-otp`.
