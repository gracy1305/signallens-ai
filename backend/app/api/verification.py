from fastapi import APIRouter, Body

from app.models.claim import Claim
from app.models.verification import VerificationResult
from app.services.verification_service import VerificationService

router = APIRouter(
    prefix="/verify",
    tags=["Verification"],
)

service = VerificationService()


@router.post(
    "/",
    response_model=VerificationResult,
    summary="Verify Claim",
)
def verify_claim(
    claim: Claim = Body(
        example={
            "company": "Ramp",
            "statement": "Ramp is actively hiring SDRs",
            "evidence": [
                {
                    "source_name": "Ramp Careers",
                    "source_type": "company_website",
                    "source_url": "https://ramp.com/careers",
                    "observed_date": "2026-07-15",
                    "supports_claim": True,
                    "note": "Multiple SDR openings listed."
                },
                {
                    "source_name": "LinkedIn Jobs",
                    "source_type": "job_board",
                    "source_url": "https://linkedin.com/jobs",
                    "observed_date": "2026-07-12",
                    "supports_claim": True,
                    "note": "Recent SDR posting."
                }
            ]
        }
    )
):
    return service.verify(claim)