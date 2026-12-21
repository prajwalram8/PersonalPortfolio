from sqlalchemy.dialects.sqlite import insert

from . import db
from .models import SiteProfile


WORK = (
    {
        "slug": "business-intelligence",
        "company": "Ghassan Aboud Group",
        "role": "Manager, Business Intelligence and Analytics",
        "location": "Dubai, UAE",
        "period": "Joined in 2021",
        "title": "One view across eight businesses",
        "intro": "I helped build a shared BI function so finance and operating teams could work from the same figures.",
        "story": "I led work on shared data infrastructure and standardised reporting models across seven source systems.",
        "outcome": "The group now produces financial reporting for all eight affiliate businesses automatically.",
        "art": "teal",
        "figure": "8",
        "figure_label": "businesses on one reporting model",
    },
    {
        "slug": "cargo-visibility",
        "company": "DP World",
        "role": "Data Scientist",
        "location": "Dubai / Hyderabad",
        "period": "2020–2021",
        "title": "Filling the gaps in cargo journeys",
        "intro": "Containers change hands many times on a journey, and some of those moves never get a timestamp.",
        "story": "I built and deployed a statistical model that estimates when a missing event happened, then integrated those estimates into a customer-facing product.",
        "outcome": "",
        "art": "logistics",
        "figure": "Gaps",
        "figure_label": "in container journeys, given estimated times",
    },
    {
        "slug": "decision-science",
        "company": "Mu Sigma",
        "role": "Decision Scientist",
        "location": "Bengaluru, India",
        "period": "Joined in 2016",
        "title": "Finding evidence in healthcare data",
        "intro": "I helped life-sciences teams study everyday care using insurance claims and electronic health records.",
        "story": "I designed and delivered studies across three therapeutic areas.",
        "outcome": "The findings were presented at conferences and published in journals.",
        "art": "sand",
        "figure": "12+",
        "figure_label": "real-world evidence studies",
    },
)


DEFAULT_PROFILE = {
    "tagline": "Data and decision scientist, based in Dubai.",
    "headline": "I turn scattered records into figures people can decide with.",
    "headline_accent": "",
    "intro": "I’ve built group-wide reporting for eight businesses, a model that fills the gaps in cargo journeys, and real-world evidence studies for life-sciences teams.",
    "location": "Dubai",
    "about_lead": "I turn scattered records into figures people can decide with.",
    "about_text": (
        "My first years in analytics were in Bengaluru, where I worked with healthcare claims and electronic health records"
        " to answer research questions. At DP World, I worked on a different puzzle: how to piece together a container’s"
        " journey when some of the timestamps are missing.\n\n"
        "In Dubai, I helped build a business intelligence function for a group with eight affiliate businesses. That work"
        " meant bringing data from different systems together and agreeing on what a number should mean before putting it"
        " on a dashboard.\n\n"
        "One question runs through all of it: what will someone do differently once they have this information?"
    ),
    "resume_headline": "Business intelligence and analytics, based in Dubai",
    "work": [{**entry, "featured": "yes"} for entry in WORK],
    "education": [
        {"institution": "SP Jain School of Global Management", "period": "2023", "title": "MBA, Finance"},
        {"institution": "M. S. Ramaiah Institute of Technology", "period": "2017",
         "title": "Bachelor of Engineering, Industrial Engineering & Management"},
    ],
    "skills": [
        {"title": "Data platforms and BI", "description": "SQL, Snowflake, BigQuery, Matillion, Power BI, and Tableau."},
        {"title": "Analysis and modeling", "description": "Python, R, and SAS for statistical modeling, text analysis, and research."},
    ],
    "publications": [
        {"title": "Demographic characteristics, healthcare costs, and treatment patterns in major depressive disorder",
         "url": "https://s3.amazonaws.com/HMP/hmp_ln/imported/2019-12/320-Demographic-Characteristics-Healthcare-Cost-an.pdf"},
        {"title": "Costs of inflammatory bowel disease–related hospitalizations",
         "url": "https://journals.lww.com/ajg/Fulltext/2020/10001/S0871_Costs_of_Inflammatory_Bowel_Disease_Related.872.aspx"},
    ],
}


def read_profile():
    record = db.session.get(SiteProfile, 1)
    return (record.content, record.revision) if record else (DEFAULT_PROFILE, 0)


def save_profile(content, revision):
    if revision:
        result = db.session.execute(
            db.update(SiteProfile).where(SiteProfile.id == 1, SiteProfile.revision == revision)
            .values(content=content, revision=revision + 1)
        )
    else:
        result = db.session.execute(
            insert(SiteProfile).values(id=1, revision=1, content=content).on_conflict_do_nothing()
        )
    db.session.commit()
    return result.rowcount == 1
