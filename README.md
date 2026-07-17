# 🚀 SignalLens AI

AI-powered evidence verification for sales and market intelligence workflows.

SignalLens AI is an explainable verification engine that evaluates B2B buying signals using structured evidence and produces an interpretable confidence score instead of a simple true/false response.

---

## Overview

Sales and GTM teams constantly encounter claims like:

- "Ramp is hiring SDRs."
- "OpenAI recently raised funding."
- "Company X expanded into Europe."

Instead of blindly trusting these statements, SignalLens AI evaluates multiple evidence sources and explains **why** a claim is considered credible.

Each verification includes:

- Confidence score
- Verification decision
- Decision breakdown
- Evidence scoring
- Source transparency

---

## Features

- AI-inspired evidence verification workflow
- Explainable confidence scoring
- Source quality evaluation
- Evidence freshness scoring
- Human-readable decision reasoning
- FastAPI REST API
- React frontend
- Pydantic request validation
- Pytest unit testing

---

## Tech Stack

### Backend

- FastAPI
- Python
- Pydantic
- Uvicorn
- Pytest

### Frontend

- React
- Axios
- Vite

---

## Project Structure

```
signallens-ai/
│
├── backend/
│   ├── app/
│   ├── api/
│   ├── services/
│   ├── models/
│   └── tests/
│
└── frontend/
    ├── src/
    ├── public/
    └── assets/
```

---

## Verification Pipeline

```
User Claim
      │
      ▼
Evidence Collection
      │
      ▼
Source Evaluation
      │
      ▼
Confidence Scoring
      │
      ▼
Verification Decision
      │
      ▼
Explainable Output
```

---

## Example

### Input

Company

```
Ramp
```

Claim

```
Ramp is actively hiring SDRs.
```

---

### Output

- ✅ Verified
- Confidence Score: **75%**

Decision Breakdown

- Source Quality (+35)
- Claim Support (+20)
- Evidence Freshness (+25)

Evidence Sources

- Company Website
- LinkedIn Jobs

---

## API

### POST `/verify`

Request

```json
{
  "company": "Ramp",
  "statement": "Ramp is actively hiring SDRs.",
  "evidence": []
}
```

Response

```json
{
  "verified": true,
  "confidence": 75,
  "company": "Ramp",
  "statement": "Ramp is actively hiring SDRs."
}
```

---

## Running Locally

### Backend

```bash
cd backend

python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

---

## Testing

Run backend tests:

```bash
pytest
```

---

## Future Improvements

- Live evidence retrieval
- Company website crawler
- Search API integrations
- LLM-assisted evidence summarization
- Dynamic confidence weighting
- Multi-source consensus scoring
- Authentication
- Deployment on Render + Vercel

---

## Author

**Gracy Patel**

MS Computer Science — DePaul University

Interested in Product Engineering, AI Infrastructure, and Explainable AI.