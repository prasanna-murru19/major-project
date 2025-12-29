import { useState } from "react";

export default function MusicForm() {
  const [form, setForm] = useState({
    emotion: "sadness",
    tempo: 60,
    instrument: "piano",
    genre: "lofi",
    scale: "minor",
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const generateMusic = async () => {
    setLoading(true);

    const response = await fetch("http://127.0.0.1:8000/generate-music", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });

    const data = await response.json();
    setResult(data);
    setLoading(false);
  };

  return (
    <div>
      <h2>🎵 Text to Music Generator</h2>

      {Object.keys(form).map((key) => (
        <input
          key={key}
          name={key}
          value={form[key]}
          onChange={handleChange}
          placeholder={key}
          style={{ display: "block", marginBottom: "10px" }}
        />
      ))}

      <button onClick={generateMusic}>
        {loading ? "Generating..." : "Generate Music"}
      </button>

      {result && (
        <div style={{ marginTop: "20px" }}>
          <p>Status: {result.status}</p>
          <p>File: {result.midi_file}</p>
        </div>
      )}
    </div>
  );
}
