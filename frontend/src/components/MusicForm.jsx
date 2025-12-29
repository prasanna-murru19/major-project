import { useState, useRef, useEffect } from "react";
import { generateMusic } from "../services/api";

export default function MusicForm() {
  const [prompt, setPrompt] = useState("");
  const [emotion, setEmotion] = useState("sad");
  const [genre, setGenre] = useState("lofi");
  const [musicUrl, setMusicUrl] = useState(null);
  const [loading, setLoading] = useState(false);

  const audioRef = useRef(null);

  const handleSubmit = async () => {
    if (!prompt) return alert("Enter some text!");

    setLoading(true);
    setMusicUrl(null); // clear previous music

    try {
      const res = await generateMusic({ prompt, emotion, genre });

      setMusicUrl(res.midi_url);
      localStorage.setItem("midiUrl", res.midi_url);

    } catch (err) {
      console.error(err);
      alert("Failed to generate music");
    }

    setLoading(false);
  };

  // Scroll to audio player once musicUrl is set
  useEffect(() => {
    if (musicUrl && audioRef.current) {
      audioRef.current.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }, [musicUrl]);

  return (
    <div className="space-y-4">
      <textarea
        placeholder="Describe the mood of your music..."
        className="w-full p-3 border rounded-xl focus:outline-none focus:ring-2 focus:ring-purple-500"
        rows="4"
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <div className="flex gap-4">
        <select
          className="w-1/2 p-2 border rounded-lg"
          value={emotion}
          onChange={(e) => setEmotion(e.target.value)}
        >
          <option>sad</option>
          <option>happy</option>
          <option>calm</option>
          <option>angry</option>
        </select>

        <select
          className="w-1/2 p-2 border rounded-lg"
          value={genre}
          onChange={(e) => setGenre(e.target.value)}
        >
          <option>lofi</option>
          <option>classical</option>
          <option>jazz</option>
          <option>pop</option>
        </select>
      </div>

      <button
        onClick={handleSubmit}
        disabled={loading}
        className="w-full bg-purple-600 hover:bg-purple-700 text-white py-3 rounded-xl font-semibold"
      >
        {loading ? "Generating..." : "🎶 Generate Music"}
      </button>

      {musicUrl && !loading && (
        <div
          ref={audioRef}
          className="mt-4 p-3 border rounded-lg bg-purple-50 animate-pulse"
        >
          <h3 className="font-semibold mb-2">Listen to your music:</h3>
          <audio controls autoPlay>
            <source src={musicUrl} type="audio/mpeg" />
            Your browser does not support the audio element.
          </audio>
        </div>
      )}
    </div>
  );
}
