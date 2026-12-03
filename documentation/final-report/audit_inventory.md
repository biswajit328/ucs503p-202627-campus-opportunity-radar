# Repository audit inventory

Audit scope: checked-in source, docs, migrations, CI/deployment files, tests/evaluation artifact, and the publicly accessible landing/login pages. No application code, database, migrations, or production write paths were changed or exercised. Audit date: 2 December 2026 (Asia/Calcutta).

## Implemented

- User registration/login with bcrypt password hashing, 24-hour HS256 bearer tokens, current-user lookup, and Student/Organizer/Admin roles in the model.
- Student profile create/read/update, skills/interests, branch, semester, year, optional preferred mode and location.
- Authenticated opportunity list, details, and search across keyword, category, skill, branch, semester, mode, location, deadline range; pagination bounds.
- Deterministic five-factor recommendation scoring with explanation reasons and eligibility filtering; candidate fetch cap of 200.
- Bookmark add/remove/list with a database uniqueness constraint.
- Application tracking create/list/status update with enumerated lifecycle.
- Organization creation, raw announcement submission, administrator pending/review/approve/reject, Gemini-based typed extraction and validation.
- Organizer/admin direct opportunity create/update/delete endpoints.
- React routes for landing, login/register, profile, dashboard, opportunities, recommendations, bookmarks, applications, organizer, admin queue, and compare.
- Alembic migrations, database indexes, GitHub Actions workflow, Vercel/Render configuration, local Docker Compose database.

## Partial or constrained

- Organizer/admin accounts exist as roles and protected endpoints, but registration defaults to Student and repository docs do not define a controlled role-provisioning procedure.
- Admin review presents extraction but approval re-extracts the text; no persisted editable reviewed extraction snapshot was verified.
- Approval service does not persist extracted eligible branches/academic levels into `opportunity_eligibility` and creates an empty registration URL.
- Scoring only considers up to 200 fetched records; deadline values are piecewise and interests use substring matching.
- Frontend marketing content includes illustrative cards and claims that are not all reflected in backend implementation; excluded from evidence claims.
- Public deployed screenshots are available only for landing/login; authenticated screenshots were not obtained.

## Not implemented / future work

- Learning from bookmarks or application behavior; a recommendation-feedback loop; a machine-learning ranking model.
- Email/push reminders, calendar integration, mobile client, semantic embeddings, organizer analytics, broad automated opportunity ingestion.
- Verified test pass count, user study, performance/load benchmark, accessibility audit, or penetration test for this report.

## Verified technology and configuration

- Frontend package manifest: React 19, TypeScript 6, Vite 8, Tailwind CSS 4, React Router 7, Context API, native fetch API client.
- Backend: Python 3.11 configured in Render, FastAPI, Pydantic 2, synchronous SQLAlchemy ORM, Alembic, PostgreSQL dialect features CITEXT/ARRAY/JSONB.
- AI: Google GenAI SDK; `gemini-3.6-flash` default model in `backend/app/ai/gemini.py`.
- Hosting configuration: Vercel SPA; Render web service; README identifies Neon PostgreSQL, though manifest takes a generic database URL.
- CI configuration: backend migration + pytest and frontend lint/build in GitHub Actions. Latest execution state not inspected.

## Data model and relationships

Physical tables: `users`, `student_profiles`, `skills`, `interests`, `student_skills`, `student_interests`, `opportunities`, `opportunity_skills`, `opportunity_eligibility`, `bookmarks`, `applications`, `organizations`, `submissions`. Relationships are detailed in Chapter 4 and Appendix B. `bookmarks` has a unique profile/opportunity pair; `opportunity_eligibility.opportunity_id` and `organizations.owner_user_id` are unique; `student_profiles.user_id` is unique.

## API surface

`POST /auth/register`, `POST /auth/login`, `GET /users/me`, `POST|GET|PUT /users/me/profile`, `GET /opportunities`, `GET /opportunities/search`, `GET /opportunities/{id}`, `POST|PUT|DELETE /opportunities[/{id}]`, `POST|DELETE /opportunities/{id}/bookmark`, `GET /bookmarks`, `GET /recommendations`, `POST|GET /applications`, `PATCH /applications/{id}`, `POST /organizations`, `POST /submissions`, `GET /submissions/pending`, `GET /submissions/{id}/review`, `POST /submissions/{id}/approve`, `POST /submissions/{id}/reject`, `POST /ingestion/extract`, `GET /health`.

## Test and evaluation evidence

- Fourteen pytest modules are present. A source scan counts 79 `test_` functions; no test run was performed. README states 74 passing tests and an older report prototype states 77; these counts conflict and are not restated as a verified result.
- Checked-in offline recommendation output covers five evaluation profiles: mean Precision@3 0.33 vs 0.20 baseline; mean NDCG@3 0.80 vs 0.28 baseline. These are transcribed values; no reproduction or broad generalization is claimed.
- Deployment URLs are listed in the README; the public Vercel landing and login pages were loaded. No authenticated flow, backend health request, or production database state was independently checked.

## Metadata and unavailable reference

The root README names the supervisor Paramveer Kaur; the prototype report lists Dr. Paramveer Sidhu. The title page therefore uses `[TO BE CONFIRMED]`. The `ParkEase_Final_Report.pdf` named in the source prompt was absent from the workspace and attachment directory when audited. The project prototype's TIET class was reused, without copying the prototype's project claims.
