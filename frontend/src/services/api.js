const BASE_URL = "http://127.0.0.1:8000";




export async function generateMusic(data) {
  const res = await fetch("http://127.0.0.1:8000/generate-music", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      emotion: data.emotion,
      genre: data.genre,
    }),
  });

  return res.json();
}
   

export const generateMusic = async ({ prompt, emotion, genre }) => {
  const res = await fetch("http://127.0.0.1:8000/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt, emotion, genre }),
  });

  return res.json();
};


