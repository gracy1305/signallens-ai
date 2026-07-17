from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, HttpUrl


class SourceType(str, Enum):
    COMPANY_WEBSITE = "company_website"
    JOB_BOARD = "job_board"
    NEWS_PUBLICATION = "news_publication"
    SOCIAL_PROFILE = "social_profile"
    DATA_PROVIDER = "data_provider"
    OTHER = "other"


class EvidenceItem(BaseModel):
    source_name: str = Field(
        min_length=2,
        max_length=100,
        description="Human-readable name of the evidence source.",
    )

    source_type: SourceType

    source_url: HttpUrl | None = None

    observed_date: date

    supports_claim: bool = True

    note: str = Field(
        min_length=3,
        max_length=500,
        description="What this source says about the claim.",
    )


class Claim(BaseModel):
    company: str = Field(
        min_length=2,
        max_length=120,
        description="Company being evaluated.",
    )

    statement: str = Field(
        min_length=3,
        max_length=300,
        description="Buying signal or claim being verified.",
    )

    evidence: list[EvidenceItem] = Field(
        min_length=1,
        max_length=20,
        description="Sources used to verify the claim.",
    )