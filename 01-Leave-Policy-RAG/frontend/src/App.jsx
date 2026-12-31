import { useState } from "react";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";
  
  const askQuestion = async (event) => {
    event.preventDefault();

    if (!question.trim() || loading) return;

    setLoading(true);
    setError("");
    setAnswer("");

    try {
      const response = await fetch(`${API_URL}/ask`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: question.trim(),
        }),
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      setAnswer(data.answer || "No answer returned.");
    } catch (err) {
      setError(`Unable to get an answer. ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="chat-card">
        <h1>📘 Leave Policy AI </h1>

        <p className="subtitle">
          Ask questions about your company's Leave Policy
        </p>

        <form onSubmit={askQuestion}>
          <textarea
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Example: How many casual leaves are allowed?"
            rows="4"
          />

          <button type="submit" disabled={loading || !question.trim()}>
            {loading ? "Generating Answer..." : "Ask AI"}
          </button>
        </form>

        {loading && <p>🤖 Qwen is generating your answer...</p>}

        {error && <p className="error">{error}</p>}

        {answer && (
          <div className="answer-box">
            <h2>AI Answer</h2>
            <p>{answer}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;