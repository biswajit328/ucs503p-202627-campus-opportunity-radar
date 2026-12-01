"""Idempotently seed the four source-verified Nexora opportunities."""

from datetime import date, datetime, timezone

from sqlalchemy import or_

from app.core.database import SessionLocal
from app.models.opportunity import (
    Opportunity,
    OpportunityCategory,
    OpportunityMode,
    OpportunityStatus,
)
from app.models.opportunity_eligibility import OpportunityEligibility
from app.models.skill import Skill


OPPORTUNITIES = [
    {
        "title": "Software Engineering Intern",
        "description": (
            "Work with GE Vernova's Grid Software team on GridOS Connect and GridOS Fabric, "
            "including software development, connectivity and integrations, deployment in "
            "customer environments, and technical documentation. The official posting lists "
            "Hyderabad and Bengaluru, India, and requires current bachelor's or master's "
            "enrollment in Computer Science, Software Engineering, Electrical Engineering, "
            "or a related field. The posting end date is December 2, 2026."
        ),
        "category": OpportunityCategory.INTERNSHIP,
        "organizer": "GE Vernova",
        # The GE posting exposes an end date of 2026-12-02 at 08:00 UTC.
        "deadline": datetime(2026, 12, 2, 8, 0, tzinfo=timezone.utc),
        "start_date": None,
        "duration": None,
        "location": "Hyderabad / Bengaluru, India",
        "mode": OpportunityMode.OFFLINE,
        "registration_url": "https://careers.gevernova.com/software-engineering-intern/job/R5050069",
        "source_url": "https://careers.gevernova.com/software-engineering-intern/job/R5050069",
        "skills": ["Java", "Python", "Go", "C++", "Git", "SDLC"],
        "branches": ["CSE", "Software Engineering", "Electrical Engineering"],
        "semesters": [],
        "uncertain": True,
    },
    {
        "title": "C2S Internship Programme 2027 — Hardware & Software Engineering",
        "description": (
            "ARM internship programme under the Government of India's Chips to Startup (C2S) "
            "programme. Bengaluru, on-site. The official page lists 6–11 months for BTech/BE, "
            "11 months for MTech/ME, and a July 2027 start. Stipend: INR 50,000/month. Software "
            "roles accept ECE, CSE, and EEE students. Requirements: greater than 7 CGPA, at least "
            "70% in Class 10 and 12, and no active backlogs. A maximum of five nominations per "
            "university are accepted across roles. Application deadline: December 13, 2026. "
            "Start date is recorded as month-level in this description because an individual "
            "start day is not published."
        ),
        "category": OpportunityCategory.INTERNSHIP,
        "organizer": "ARM / Chips to Startup (MeitY)",
        # Date-only deadline normalized to end-of-day IST for UI date rendering.
        "deadline": datetime(2026, 12, 13, 18, 29, 59, tzinfo=timezone.utc),
        "start_date": None,
        "duration": "6–11 months (BTech/BE); 11 months (MTech/ME)",
        "location": "Bengaluru, India",
        "mode": OpportunityMode.OFFLINE,
        "registration_url": "https://www.c2s.gov.in/internship.jsp",
        "source_url": "https://www.c2s.gov.in/internship.jsp",
        "skills": ["Programming", "Computer Architecture", "Operating Systems", "Embedded Systems", "Computer Networks"],
        "branches": ["CSE", "ECE", "EEE"],
        "semesters": [],
        "uncertain": False,
    },
    {
        "title": "NICSI Winter Internship 2026",
        "description": (
            "Six-month paid Winter internship offered by National Informatics Centre Services "
            "Incorporated (NICSI), based in New Delhi, with 30 positions per batch. Domains in "
            "the official scheme include AI/ML (including LLMs, Agentic AI and Generative AI), "
            "cybersecurity, data science, software development, cloud/data centre, systems "
            "administration and DBA. The scheme describes the Winter batch as January–June and "
            "publishes an application window of November 20–December 20, 2026. Stipend amount "
            "is not specified. The NICSI application page explains its current submission "
            "instructions and required prescribed form, marksheets and college NOC."
        ),
        "category": OpportunityCategory.INTERNSHIP,
        "organizer": "National Informatics Centre Services Incorporated (NICSI)",
        # Date-only deadline normalized to end-of-day IST for UI date rendering.
        "deadline": datetime(2026, 12, 20, 18, 29, 59, tzinfo=timezone.utc),
        "start_date": None,
        "duration": "6 months",
        "location": "New Delhi, India",
        "mode": OpportunityMode.OFFLINE,
        "registration_url": "https://nicsi.nic.in/nicsi/internship/apply/",
        "source_url": "https://nicsi.nic.in/nicsi/internship/",
        "skills": ["AI/ML", "Agentic AI", "Generative AI", "Cybersecurity", "Cloud", "Data Science", "Software Development", "System Administration", "DBA"],
        "branches": ["CSE", "IT", "ECE", "AI", "Data Science", "Cybersecurity", "Software Development", "Cloud Computing"],
        "semesters": [],
        "uncertain": True,
    },
    {
        "title": "Rack It Up 2026 — 48-Hour Online Hackathon",
        "description": (
            "Free 48-hour online hackathon organised by Rack'Em and Karma Enterprises, open to "
            "developers and students across India. Event runs December 11–13, 2026 (6 PM IST "
            "December 11 to 6 PM IST December 13). Solo participation is allowed; teams may have "
            "1–4 members. Themes: AI for Everyday India, Student Life & Learning, Local Business "
            "& Commerce, Developer Tools & Infrastructure, and Open Innovation. Participants "
            "must submit a live deployed project, public code repository, and demo video. "
            "Registration closes December 8, 2026 at 7 PM IST."
        ),
        "category": OpportunityCategory.HACKATHON,
        "organizer": "Rack'Em / Karma Enterprises",
        "deadline": datetime(2026, 12, 8, 13, 30, tzinfo=timezone.utc),
        "start_date": date(2026, 12, 11),
        "duration": "48 hours (December 11–13, 2026)",
        "location": "Online, India",
        "mode": OpportunityMode.ONLINE,
        "registration_url": "https://rackitup.karmaenterprises.tech/",
        "source_url": "https://rackitup.karmaenterprises.tech/",
        "skills": [],
        "branches": [],
        "semesters": [],
        "uncertain": True,
    },
]


def main() -> None:
    inserted = 0
    duplicates = 0
    db = SessionLocal()
    try:
        for item in OPPORTUNITIES:
            existing = (
                db.query(Opportunity)
                .filter(
                    or_(
                        Opportunity.registration_url == item["registration_url"],
                        Opportunity.source_url == item["source_url"],
                    )
                )
                .first()
            )
            if existing:
                duplicates += 1
                continue

            skills = []
            for name in item["skills"]:
                skill = db.query(Skill).filter(Skill.name == name).first()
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
            inserted += 1

        db.commit()
        print(f"inserted={inserted}")
        print(f"skipped_duplicates={duplicates}")
        for item in OPPORTUNITIES:
            row = db.query(Opportunity).filter(Opportunity.registration_url == item["registration_url"]).first()
            if row:
                print(f"verified id={row.id} category={row.category.value} status={row.status.value} deadline={row.deadline.isoformat()} title={row.title}")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
