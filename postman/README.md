# API Testing & Data Integrity — RealWorld (Conduit)

This folder contains the **Postman API test suite** and **SQL verification queries** for Phase 3 (API & Database Testing).

## Files
- `Conduit_API.postman_collection.json` — API test collection covering Authentication (Bearer token chaining), Article CRUD, Negative validation (422), and JS assertions (HTTP status, response time, JSON schema).
- `Conduit_Env.postman_environment.json` — Postman environment variables (`base_url`, `auth_token`, `article_slug`, test credentials).
- `sql_data_integrity_checks.sql` — Starter SQL queries for verifying backend data integrity and confirming XSS/SQLi payloads are sanitized or rejected.

## How to Run
1. Open **Postman** and click **Import**.
2. Import both `Conduit_API.postman_collection.json` and `Conduit_Env.postman_environment.json`.
3. Select the **Conduit Environment** in the top-right dropdown and update `base_url` to your target Conduit API endpoint (e.g., `https://api.realworld.show/api` or local backend).
4. Run the collection via **Collection Runner** (or via CLI with `newman`).
