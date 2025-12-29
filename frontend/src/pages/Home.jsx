import MusicForm from "../components/MusicForm";
import MusicPlayer from "../components/MusicPlayer";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-700 via-purple-700 to-pink-600 p-6">
      <h1 className="text-4xl font-bold text-white text-center mb-8">
        🎵 AI Music Composer
      </h1>

      <div className="max-w-3xl mx-auto bg-white rounded-2xl shadow-xl p-6">
        <MusicForm />
        <MusicPlayer />
      </div>
    </div>
  );
}
