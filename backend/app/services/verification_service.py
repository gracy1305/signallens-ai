from datetime import date

from app.models.claim import Claim, SourceType
from app.models.verification import (
    EvidenceScore,
    VerificationResult,
)


class VerificationService:

    def verify(self, claim: Claim) -> VerificationResult:

        confidence = 0
        evidence_scores = []

        today = date.today()

        for evidence in claim.evidence:

            score = 0
            reasons = []

            # ---------- Source Quality ----------

            source_points = {
                SourceType.COMPANY_WEBSITE: 35,
                SourceType.JOB_BOARD: 25,
                SourceType.NEWS_PUBLICATION: 30,
                SourceType.DATA_PROVIDER: 30,
                SourceType.SOCIAL_PROFILE: 15,
                SourceType.OTHER: 10,
            }

            score += source_points[evidence.source_type]
            reasons.append(
                f"{evidence.source_type.value.replace('_', ' ').title()} source"
            )

            # ---------- Supports Claim ----------

            if evidence.supports_claim:
                score += 20
                reasons.append("Supports the claim")
            else:
                score -= 20
                reasons.append("Contradicts the claim")

            # ---------- Freshness ----------

            age = (today - evidence.observed_date).days

            if age <= 30:
                score += 25
                reasons.append("Recent evidence")

            elif age <= 90:
                score += 15
                reasons.append("Moderately recent")

            else:
                score += 5
                reasons.append("Older evidence")

            score = max(0, min(score, 100))

            evidence_scores.append(
                EvidenceScore(
                    source_name=evidence.source_name,
                    source_type=evidence.source_type,
                    source_score=source_points[evidence.source_type],
                    freshness_score=25 if age <= 30 else 15 if age <= 90 else 5,
                    support_score=20 if evidence.supports_claim else 0,
                    total_score=score,
                    supports_claim=evidence.supports_claim,
                    explanation=", ".join(reasons),
                    )
            )

        if evidence_scores:
            confidence = round(
                sum(item.total_score for item in evidence_scores)
                / len(evidence_scores)
            )

        verified = confidence >= 70

        if verified:
            explanation = (
                "Multiple evidence signals indicate this claim is credible."
            )
        else:
            explanation = (
                "Evidence is weak or inconsistent."
            )

        return VerificationResult(
            company=claim.company,
            statement=claim.statement,
            verified=verified,
            confidence=confidence,
            explanation=explanation,
            evidence_scores=evidence_scores,
        )


service = VerificationService()