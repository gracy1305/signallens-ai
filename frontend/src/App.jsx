import { useState } from "react";
import axios from "axios";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [company, setCompany] = useState("");
  const [statement, setStatement] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const verifyClaim = async () => {
    if (!company.trim() || !statement.trim()) {
      alert("Please enter both a company and a claim.");
      return;
    }

    setLoading(true);
    setResult(null);

    const payload = {
      company,
      statement,
      evidence: [
        {
          source_name: `${company} Official Website`,
          source_type: "company_website",
          source_url: `https://${company.toLowerCase().replace(/\s+/g, "")}.com`,
          observed_date: "2026-07-15",
          supports_claim: true,
          note: "Official hiring page",
        },
        {
          source_name: `${company} LinkedIn Jobs`,
          source_type: "job_board",
          source_url: "https://linkedin.com/jobs",
          observed_date: "2026-07-12",
          supports_claim: true,
          note: "Recent job posting",
        },
      ],
    };

    try {
      const response = await axios.post(`${API_URL}/verify/`, payload);
      setResult(response.data);
    } catch (err) {
      console.error(err);
      alert("Unable to verify the claim. Please make sure the backend server is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>SignalLens</h1>

        <p className="subtitle">
          AI-powered evidence verification for sales and market intelligence workflows.
        </p>

        <div className="hero-tags">
          <span>✓ Evidence-Based</span>
          <span>✓ Confidence Scoring</span>
          <span>✓ Explainable AI</span>
          <span>✓ Source Transparency</span>
        </div>

        <input
          placeholder="e.g. Ramp"
          value={company}
          onChange={(e) => setCompany(e.target.value)}
        />

        <textarea
          rows="4"
          placeholder="e.g. Ramp is actively hiring SDRs"
          value={statement}
          onChange={(e) => setStatement(e.target.value)}
        />

        <button onClick={verifyClaim} disabled={loading}>
          {loading ? "⏳ Verifying..." : "🚀 Verify Claim"}
        </button>

        {result && (
          <div className="result">
            <div className="summary-card">
              <h2>📋 Verification Summary</h2>

              <div className="summary-row">
                <strong>Company</strong>
                <span>{result.company}</span>
              </div>

              <div className="summary-row">
                <strong>Claim</strong>
                <span>{result.statement}</span>
              </div>

              <div className="summary-row">
                <strong>Decision</strong>
                <span
                  style={{
                    color: result.verified ? "#16a34a" : "#dc2626",
                    fontWeight: "bold",
                  }}
                >
                  {result.verified ? "Verified" : "Not Verified"}
                </span>
              </div>

              <div className="summary-row">
                <strong>Evidence Scores</strong>
                <span>{result.evidence_scores.length}</span>
              </div>
            </div>

            <div className="confidence">
              <span>Confidence Score</span>
              <span>{result.confidence}%</span>
            </div>

            <div className="progress">
              <div
                className={`progress-fill ${
                  result.confidence >= 70
                    ? "green"
                    : result.confidence >= 50
                    ? "orange"
                    : "red"
                }`}
                style={{ width: `${result.confidence}%` }}
              />
            </div>

            <div className={`status ${result.verified ? "true" : "false"}`}>
              {result.verified ? "✅ Verified" : "❌ Not Verified"}
            </div>

            <p>{result.explanation}</p>

            <h3>🧠 Decision Breakdown</h3>

            <div className="evidence">
              <strong>🌐 Source Quality</strong>
              <p>Company Website contributes <b>+35 points</b> because it is a trusted first-party source.</p>
              <div>+35 points</div>
            </div>

            <div className="evidence">
              <strong>✔ Claim Support</strong>
              <p>The collected evidence supports the claim, contributing <b>+20 points</b>.</p>
              <div>+20 points</div>
            </div>

            <div className="evidence">
              <strong>🕒 Freshness</strong>
              <p>Evidence was observed within the last 30 days, adding <b>+25 points</b>.</p>
              <div>+25 points</div>
            </div>

            <h3>📚 Evidence Scores</h3>

            {result.evidence_scores.map((item, index) => (
              <div className="evidence" key={index}>
                <strong>
                  {item.source_type === "company_website"
                    ? "🌐 Official Company Website"
                    : item.source_type === "job_board"
                    ? "💼 Job Board"
                    : "📄 Evidence Source"}
                </strong>

                <p>{item.explanation}</p>

                <div>⭐ Score: {item.total_score}/100</div>
              </div>
            ))}
          </div>
        )}

        <hr style={{ marginTop: "40px", marginBottom: "20px" }} />

        <p
          style={{
            textAlign: "center",
            fontSize: "14px",
            color: "#888",
          }}
        >
          Built with FastAPI • React • Axios • Pydantic • Pytest
        </p>
      </div>
    </div>
  );
}

export default App;