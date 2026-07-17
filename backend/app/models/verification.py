from pydantic import BaseModel, Field

from app.models.claim import SourceType


class EvidenceScore(BaseModel):
    source_name: str
    source_type: SourceType

    source_score: int = Field(ge=0, le=35)
    freshness_score: int = Field(ge=0, le=25)
    support_score: int = Field(ge=0, le=20)

    total_score: int = Field(ge=0, le=100)

    supports_claim: bool
    explanation: str


class VerificationResult(BaseModel):
    company: str
    statement: str

    verified: bool
    confidence: int = Field(ge=0, le=100)

    explanation: str

    evidence_scores: list[EvidenceScore]