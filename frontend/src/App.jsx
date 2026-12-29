import { useState, useEffect } from "react";
import "./App.css";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function App() {
  const [text, setText] = useState("");
  const [label, setLabel] = useState("");
  const [reviews, setReviews] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function loadReviews() {
    try {
      const res = await fetch(`${API}/reviews`);
      if (!res.ok) throw new Error();
      setReviews(await res.json());
    } catch {
      setError("Could not load reviews. Is the backend running?");
    }
  }

  useEffect(() => { loadReviews(); }, []);

  async function analyze() {
    setLoading(true);
    setError("");
    setLabel("");
    try {
      const res = await fetch(`${API}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text.trim() }),
      });
      if (!res.ok) throw new Error();
      setLabel((await res.json()).label);
      setText("");
      await loadReviews();
    } catch {
      setError("Analysis failed. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  const count = name => reviews.filter(r => r.label === name).length;

  return (
    <main>
      <h1>Feedback Analyzer</h1>
      <textarea value={text} maxLength={1000} placeholder="Type a review..."
                onChange={e => setText(e.target.value)} />
      <button onClick={analyze} disabled={loading || !text.trim()}>
        {loading ? "Analyzing..." : "Analyze"}
      </button>
      {error && <p className="negative">{error}</p>}
      {label && <p className={label}>Result: {label}</p>}
      <p>Positive: {count("positive")} | Neutral: {count("neutral")} | Negative: {count("negative")}</p>
      <ul>
        {reviews.map(r => <li key={r.id}>{r.text}: <span className={r.label}>{r.label}</span></li>)}
      </ul>
    </main>
  );
}