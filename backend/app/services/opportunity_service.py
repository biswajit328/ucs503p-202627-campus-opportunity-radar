from urllib.parse import urlsplit, urlunsplit

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models.opportunity import Opportunity
from app.models.opportunity_eligibility import OpportunityEligibility
from app.repositories.opportunity_repository import (
    create_opportunity,
    delete_opportunity,
    get_opportunity_by_id,
    list_opportunities,
    search_opportunities,
)
from app.repositories.skill_repository import get_or_create_skill
from app.schemas.opportunity import OpportunityCreate, OpportunityUpdate


class OpportunityNotFoundError(Exception):
    pass


class DuplicateOpportunityError(Exception):
    def __init__(self, opportunity_id: int):
        self.opportunity_id = opportunity_id
        super().__init__(f"A matching opportunity already exists (ID {opportunity_id})")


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
    if port and not ((parts.scheme.casefold() == "https" and port == 443) or (parts.scheme.casefold() == "http" and port == 80)):
        host = f"{host}:{port}"
    if parts.username or parts.password:
        host = parts.netloc.casefold()
    path = parts.path.rstrip("/") or "/"
    return urlunsplit((parts.scheme.casefold(), host, path, parts.query, ""))


def _check_duplicate(db: Session, title: str, organizer: str, registration_url: str | None, exclude_id: int | None = None) -> None:
    normalized_title = _normalize_text(title)
    normalized_organizer = _normalize_text(organizer)
    normalized_url = _normalize_url(registration_url)

    # Serialize writes for these keys so two requests cannot pass the check together.
    if db.bind is not None and db.bind.dialect.name == "postgresql":
        lock_keys = [f"nexora-opportunity-title-org:{normalized_title}:{normalized_organizer}"]
        if normalized_url:
            lock_keys.append(f"nexora-opportunity-url:{normalized_url}")
        for lock_key in sorted(lock_keys):
            db.execute(text("SELECT pg_advisory_xact_lock(hashtext(:lock_key))"), {"lock_key": lock_key})

    for existing in db.query(Opportunity).all():
        if existing.id == exclude_id:
            continue
        same_identity = (
            _normalize_text(existing.title) == normalized_title
            and _normalize_text(existing.organizer) == normalized_organizer
        )
        same_real_url = (
            normalized_url
            # Test/demo rows commonly use example.com as a shared placeholder.
            and urlsplit(normalized_url).hostname not in {"example.com", "www.example.com"}
            and _normalize_url(existing.registration_url) == normalized_url
        )
        if same_identity or same_real_url:
            raise DuplicateOpportunityError(existing.id)


def _dedup_skills(db: Session, names: list[str]):
    objs = [get_or_create_skill(db, name) for name in names]
    return list({s.id: s for s in objs}.values())


def create_new_opportunity(db: Session, user: User, payload: OpportunityCreate) -> Opportunity:
    if user.role != UserRole.ADMIN:
        org = get_organization_by_owner(db, user.id)
        if not org or payload.organizer != org.name:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Organizer name must match your organization")

    _check_duplicate(db, payload.title, payload.organizer, payload.registration_url)

    opportunity = Opportunity(
        title=payload.title,
        description=payload.description,
        category=payload.category,
        organizer=payload.organizer,
        deadline=payload.deadline,
        start_date=payload.start_date,
        duration=payload.duration,
        location=payload.location,
        mode=payload.mode,
        registration_url=payload.registration_url,
        source_url=payload.source_url,
        source_type="admin" if user.role == UserRole.ADMIN else "organizer",
    )
    opportunity.skills = _dedup_skills(db, payload.skills)
    opportunity.eligibility = OpportunityEligibility(
        eligible_branches=payload.eligibility.eligible_branches,
        eligible_semesters=payload.eligibility.eligible_semesters,
        is_uncertain=payload.eligibility.is_uncertain,
    )
    return create_opportunity(db, opportunity)


def get_opportunity(db: Session, opportunity_id: int) -> Opportunity:
    opportunity = get_opportunity_by_id(db, opportunity_id)
    if not opportunity:
        raise OpportunityNotFoundError()
    return opportunity


def list_all_opportunities(db: Session, skip: int = 0, limit: int = 20) -> list[Opportunity]:
    return list_opportunities(db, skip=skip, limit=limit)


from app.models.user import User, UserRole
from app.repositories.organization_repository import get_organization_by_owner
from fastapi import HTTPException, status

def _authorize_opportunity_modification(db: Session, user: User, opportunity: Opportunity):
    if user.role == UserRole.ADMIN:
        return
    org = get_organization_by_owner(db, user.id)
    if not org or opportunity.organizer != org.name:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to modify this opportunity")


def update_existing_opportunity(db: Session, user: User, opportunity_id: int, payload: OpportunityUpdate) -> Opportunity:
    opportunity = get_opportunity_by_id(db, opportunity_id)
    if not opportunity:
        raise OpportunityNotFoundError()

    _authorize_opportunity_modification(db, user, opportunity)

    update_data = payload.model_dump(exclude_unset=True, exclude={"skills", "eligibility"})
    _check_duplicate(
        db,
        update_data.get("title", opportunity.title),
        update_data.get("organizer", opportunity.organizer),
        update_data.get("registration_url", opportunity.registration_url),
        exclude_id=opportunity.id,
    )
    for field, value in update_data.items():
        setattr(opportunity, field, value)

    if payload.skills is not None:
        opportunity.skills = _dedup_skills(db, payload.skills)

    if payload.eligibility is not None:
        opportunity.eligibility.eligible_branches = payload.eligibility.eligible_branches
        opportunity.eligibility.eligible_semesters = payload.eligibility.eligible_semesters
        opportunity.eligibility.is_uncertain = payload.eligibility.is_uncertain

    db.commit()
    db.refresh(opportunity)
    return opportunity

def search_all_opportunities(db: Session, **filters) -> list[Opportunity]:
    return search_opportunities(db, **filters)

def delete_opportunity_by_id(db: Session, user: User, opportunity_id: int) -> None:
    opportunity = get_opportunity_by_id(db, opportunity_id)
    if not opportunity:
        raise OpportunityNotFoundError()

    _authorize_opportunity_modification(db, user, opportunity)

    delete_opportunity(db, opportunity)
