// import { useState } from "react";
import { useState, useEffect } from "react";

export default function App() {
  const [text, setText] = useState("");
  const [label, setLabel] = useState("");

  async function analyze() {
    const res = await fetch("http://localhost:8000/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    setLabel((await res.json()).label);
    loadReviews();
  }

  const [reviews, setReviews] = useState([]);

async function loadReviews() {
  const res = await fetch("http://localhost:8000/reviews");
  setReviews(await res.json());
}

useEffect(() => { loadReviews(); }, []);

  return (
    <div>
      <textarea value={text} onChange={e => setText(e.target.value)} />
      <button onClick={analyze}>Analyze</button>
      <p>{label}</p>
      <p>Positive Reviews: {reviews.filter(r => r.label === "positive").length}</p>
      <ul>
        {reviews.map(r => <li key={r.id}>{r.text}: {r.label}</li>)}
      </ul>
    </div>
  );
}