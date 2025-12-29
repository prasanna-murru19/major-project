

import { useEffect, useState } from "react";

export default function MusicPlayer() {
  const [midiUrl, setMidiUrl] = useState(null);

  useEffect(() => {
    const url = localStorage.getItem("midiUrl");
    if (url) setMidiUrl(url);
  }, []);

  if (!midiUrl) return null;

  return (
    <div className="mt-6 text-center">
      <a
        href={midiUrl}
        download
        className="bg-green-600 text-white px-6 py-3 rounded-xl"
      >
        ⬇ Download MIDI
      </a>
    </div>
  );
}
