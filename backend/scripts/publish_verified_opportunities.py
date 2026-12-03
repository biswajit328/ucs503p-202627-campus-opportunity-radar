"""Safely publish verified opportunity records to a confirmed Neon branch.

Default execution is a read-only production dry run. Use --plan to inspect the
payloads without Neon configuration. A write requires both --apply and an
interactive confirmation of the exact Neon target.
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit

import requests
from sqlalchemy import create_engine, select, text
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from app.models.application import Application
from app.models.bookmark import Bookmark
from app.models.opportunity import (
    Opportunity,
    OpportunityStatus,
    opportunity_skills,
)
from app.models.opportunity_eligibility import OpportunityEligibility
from app.models.skill import Skill
from app.models.submission import Submission
from app.models.user import User
from scripts.seed_verified_opportunities import OPPORTUNITIES as VERIFIED_SOURCE_ROWS


# These are the official source and application destinations. Rack It Up's
# actual application is hosted on Unstop; the source page is the organizer's.
URLS = {
    "Software Engineering Intern": {
        "source_url": "https://careers.gevernova.com/software-engineering-intern/job/R5050069",
        "registration_url": (
            "https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/Hyderabad/"
            "Software-Engineering-Intern_R5050069-1"
        ),
    },
    "C2S Internship Programme 2027 — Hardware & Software Engineering": {
        "source_url": "https://www.c2s.gov.in/internship.jsp",
        "registration_url": "https://www.c2s.gov.in/internship.jsp",
    },
    "NICSI Winter Internship 2026": {
        "source_url": "https://nicsi.nic.in/nicsi/internship/",
        "registration_url": "https://nicsi.nic.in/nicsi/internship/apply/",
    },
    "Rack It Up 2026 — 48-Hour Online Hackathon": {
        "source_url": "https://rackitup.karmaenterprises.tech/",
        "registration_url": (
            "https://unstop.com/hackathons/rack-it-up-2026-48-hour-online-hackathon-"
            "by-rackem-karma-enterprises-1777639"
        ),
    },
}


def _normalize_text(value: str | None) -> str:
    return " ".join((value or "").casefold().split())


def _normalize_url(value: str | None) -> str:
    value = (value or "").strip()
    if not value:
        return ""
    parts = urlsplit(value)
    host = (parts.hostname or "").casefold()
    try:
        port = parts.port
    except ValueError:
        return value.casefold().rstrip("/")
    if port and not (
        (parts.scheme.casefold() == "https" and port == 443)
        or (parts.scheme.casefold() == "http" and port == 80)
    ):
        host = f"{host}:{port}"
    path = parts.path.rstrip("/") or "/"
    return urlunsplit((parts.scheme.casefold(), host, path, parts.query, ""))


def _payloads() -> list[dict]:
    payloads = []
    for source in VERIFIED_SOURCE_ROWS:
        item = dict(source)
        item.update(URLS[item["title"]])
        payloads.append(item)
    return payloads


def _print_plan(payloads: list[dict], now: datetime) -> None:
    print(f"Plan time (UTC): {now.isoformat()}")
    print("Write mode: none; no production connection or database changes in --plan mode")
    for item in payloads:
        deadline = item["deadline"]
        state = "ELIGIBLE_BY_DEADLINE" if deadline >= now else "EXPIRED_SKIP"
        print(
            f"{state} | {item['title']} | {item['organizer']} | "
            f"{item['category'].value} | {item['mode'].value} | "
            f"deadline={deadline.isoformat()} | status=APPROVED"
        )
        print(f"  registration_url={item['registration_url']}")
        print(f"  source_url={item['source_url']}")


def _neon_api_get(path: str, api_key: str) -> dict:
    response = requests.get(
        f"https://console.neon.tech/api/v2{path}",
        headers={"Authorization": f"Bearer {api_key}", "Accept": "application/json"},
        timeout=20,
    )
    if not response.ok:
        # Avoid echoing response bodies or request headers that could contain
        # deployment metadata. The status code is sufficient for diagnosis.
        raise RuntimeError(f"Neon API read failed with HTTP {response.status_code}")
    return response.json()


def _verified_target():
    required = (
        "NEON_PRODUCTION_DATABASE_URL",
        "NEON_API_KEY",
        "NEON_PROJECT_ID",
        "NEON_BRANCH_ID",
        "NEON_EXPECTED_BRANCH_NAME",
        "NEON_EXPECTED_DATABASE",
    )
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise RuntimeError("Missing required Neon target settings: " + ", ".join(missing))

    raw_url = os.environ["NEON_PRODUCTION_DATABASE_URL"]
    url = make_url(raw_url)
    host = (url.host or "").casefold()
    database = (url.database or "").casefold()
    if not host.endswith(".neon.tech") or not host.startswith("ep-"):
        raise RuntimeError("Target host is not a Neon endpoint; refusing to continue")
    if database != os.environ["NEON_EXPECTED_DATABASE"].casefold():
        raise RuntimeError("Target database does not match NEON_EXPECTED_DATABASE")
    if os.getenv("NEXORA_TESTING") == "1":
        raise RuntimeError("Refusing production publication while NEXORA_TESTING=1")

    project_id = os.environ["NEON_PROJECT_ID"]
    branch_id = os.environ["NEON_BRANCH_ID"]
    api_key = os.environ["NEON_API_KEY"]
    branches = _neon_api_get(f"/projects/{project_id}/branches?limit=400", api_key).get("branches", [])
    branch = next((row for row in branches if row.get("id") == branch_id), None)
    if not branch:
        raise RuntimeError("NEON_BRANCH_ID was not found in NEON_PROJECT_ID")
    if branch.get("name") != os.environ["NEON_EXPECTED_BRANCH_NAME"]:
        raise RuntimeError("Neon branch name does not match NEON_EXPECTED_BRANCH_NAME")
    if branch.get("primary") is not True:
        raise RuntimeError("Target Neon branch is not marked primary; refusing production write")

    endpoints = _neon_api_get(
        f"/projects/{project_id}/branches/{branch_id}/endpoints", api_key
    ).get("endpoints", [])

    def host_key(value: str) -> str:
        return value.casefold().replace("-pooler.", ".")

    endpoint = next(
        (row for row in endpoints if host_key(row.get("host", "")) == host_key(host)),
        None,
    )
    if not endpoint or endpoint.get("type") != "read_write":
        raise RuntimeError("Connection host is not a read/write endpoint on the expected branch")
    if endpoint.get("current_state") not in {"ready", "idle", "active"}:
        raise RuntimeError("Neon endpoint is not ready; refusing to continue")

    # Require TLS for the production database connection.
    url = url.set(drivername="postgresql+psycopg")
    if not url.query.get("sslmode"):
        url = url.update_query_dict({"sslmode": "require"})
    identity = {
        "host": host,
        "database": database,
        "branch_id": branch_id,
        "branch_name": branch["name"],
    }
    return url, identity


def _find_duplicate(db: Session, item: dict) -> Opportunity | None:
    title = _normalize_text(item["title"])
    organizer = _normalize_text(item["organizer"])
    urls = {
        _normalize_url(item["registration_url"]),
        _normalize_url(item["source_url"]),
    }
    for existing in db.scalars(select(Opportunity)).all():
        same_identity = (
            _normalize_text(existing.title) == title
            and _normalize_text(existing.organizer) == organizer
        )
        same_url = bool(
            urls.intersection(
                {
                    _normalize_url(existing.registration_url),
                    _normalize_url(existing.source_url),
                }
                - {""}
            )
        )
        if same_identity or same_url:
            return existing
    return None


def _lock_duplicate_keys(db: Session, item: dict) -> None:
    keys = [
        f"nexora-opportunity-title-org:{_normalize_text(item['title'])}:{_normalize_text(item['organizer'])}"
    ]
    for value in (item["registration_url"], item["source_url"]):
        normalized = _normalize_url(value)
        if normalized:
            keys.append(f"nexora-opportunity-url:{normalized}")
    for key in sorted(keys):
        db.execute(text("SELECT pg_advisory_xact_lock(hashtext(:lock_key))"), {"lock_key": key})


def _snapshot(db: Session) -> dict[str, tuple]:
    tables = {
        "opportunities": Opportunity.__table__,
        "users": User.__table__,
        "applications": Application.__table__,
        "bookmarks": Bookmark.__table__,
        "submissions": Submission.__table__,
    }
    return {
        name: tuple(tuple(row) for row in db.execute(select(table)).all())
        for name, table in tables.items()
    }


def _apply(payloads: list[dict], database_url, identity: dict) -> None:
    engine = create_engine(database_url, pool_pre_ping=True)
    inserted, duplicate_skips, expired = [], [], []
    try:
        with Session(engine) as db:
            with db.begin():
                before = _snapshot(db)
                before_opportunity_ids = {row[0] for row in before["opportunities"]}
                for item in payloads:
                    # Recheck at insertion time so a slow preflight cannot leave
                    # an opportunity active after its deadline has passed.
                    if item["deadline"] < datetime.now(timezone.utc):
                        expired.append((item["title"], item["deadline"]))
                        continue

                    _lock_duplicate_keys(db, item)
                    existing = _find_duplicate(db, item)
                    if existing:
                        duplicate_skips.append((item["title"], existing.id))
                        continue

                    skills = []
                    for name in item["skills"]:
                        skill = db.scalar(select(Skill).where(Skill.name == name))
                        if skill is None:
                            skill = Skill(name=name)
                            db.add(skill)
                            db.flush()
                        skills.append(skill)

                    opportunity = Opportunity(
                        title=item["title"],
                        description=item["description"],
                        category=item["category"],
                        organizer=item["organizer"],
                        deadline=item["deadline"],
                        start_date=item["start_date"],
                        duration=item["duration"],
                        location=item["location"],
                        mode=item["mode"],
                        registration_url=item["registration_url"],
                        source_url=item["source_url"],
                        source_type="verified_seed",
                        status=OpportunityStatus.APPROVED,
                        skills=skills,
                        eligibility=OpportunityEligibility(
                            eligible_branches=item["branches"],
                            eligible_semesters=item["semesters"],
                            is_uncertain=item["uncertain"],
                        ),
                    )
                    db.add(opportunity)
                    db.flush()
                    inserted.append(opportunity)

                after = _snapshot(db)
                for table in ("users", "applications", "bookmarks", "submissions"):
                    if after[table] != before[table]:
                        raise RuntimeError(f"Unexpected changes to protected table {table}; rolling back")
                after_existing = {
                    row[0]: row
                    for row in after["opportunities"]
                    if row[0] in before_opportunity_ids
                }
                if after_existing != {row[0]: row for row in before["opportunities"]}:
                    raise RuntimeError("An existing opportunity changed; rolling back")

            print(f"Verified target: {identity['host']} / {identity['database']} / {identity['branch_name']} ({identity['branch_id']})")
            print("Inserted:", [(row.id, row.title, row.deadline.isoformat()) for row in inserted])
            print("Skipped duplicates:", duplicate_skips)
            print("Expired and skipped:", expired)
    finally:
        engine.dispose()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", action="store_true", help="Print payloads only; no database connection")
    parser.add_argument("--apply", action="store_true", help="Prepare an insert after confirming the Neon target")
    args = parser.parse_args()
    if args.plan and args.apply:
        parser.error("--plan and --apply are mutually exclusive")

    payloads = _payloads()
    if args.plan:
        _print_plan(payloads, datetime.now(timezone.utc))
        return 0

    try:
        database_url, identity = _verified_target()
    except Exception as exc:
        print(f"Preflight failed: {exc}", file=sys.stderr)
        return 2

    if not args.apply:
        # Production dry-run opens a transaction for reads only.
        engine = create_engine(database_url, pool_pre_ping=True)
        try:
            with Session(engine) as db:
                print(f"Verified target: {identity['host']} / {identity['database']} / {identity['branch_name']} ({identity['branch_id']})")
                now = datetime.now(timezone.utc)
                for item in payloads:
                    duplicate = _find_duplicate(db, item)
                    state = "EXPIRED_SKIP" if item["deadline"] < now else (f"DUPLICATE_SKIP id={duplicate.id}" if duplicate else "INSERT")
                    print(f"{state} | {item['title']} | deadline={item['deadline'].isoformat()}")
        finally:
            engine.dispose()
        print("Dry run only; no rows were changed. Add --apply and confirm the target to write.")
        return 0

    phrase = f"PUBLISH VERIFIED OPPORTUNITIES TO {identity['branch_name']} / {identity['database']}"
    print(f"Target: {identity['host']} / {identity['database']} / {identity['branch_name']} ({identity['branch_id']})")
    if input(f"Type exactly: {phrase}\n> ").strip() != phrase:
        print("Confirmation did not match; no rows were changed.")
        return 3
    _apply(payloads, database_url, identity)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
