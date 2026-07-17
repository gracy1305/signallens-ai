from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_verify_claim():

    payload = {
        "company": "Ramp",
        "statement": "Ramp is actively hiring SDRs",
        "evidence": [
            {
                "source_name": "Ramp Careers",
                "source_type": "company_website",
                "source_url": "https://ramp.com/careers",
                "observed_date": "2026-07-15",
                "supports_claim": True,
                "note": "Hiring page"
            }
        ]
    }

    response = client.post("/verify/", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["company"] == "Ramp"
    assert "confidence" in data
    assert "evidence_scores" in data