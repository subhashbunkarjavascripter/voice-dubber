import React, { useState, useRef } from "react";

export default function App() {
  const [recording, setRecording] = useState(false);
  const [processing, setProcessing] = useState(false);
  const [audioURL, setAudioURL] = useState(null);
  const [transcript, setTranscript] = useState("");
  const [translated, setTranslated] = useState("");

  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  const startRecording = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({
      audio: true,
    });

    const mediaRecorder = new MediaRecorder(stream);
    mediaRecorderRef.current = mediaRecorder;
    audioChunksRef.current = [];

    mediaRecorder.ondataavailable = (e) => {
      audioChunksRef.current.push(e.data);
    };

    mediaRecorder.onstop = async () => {
      setProcessing(true);

      const blob = new Blob(audioChunksRef.current, {
        type: "audio/webm",
      });

      const formData = new FormData();
      formData.append("audio", blob, "recording.webm");

      try {
        const response = await fetch("http://localhost:5001/upload", {
          method: "POST",
          body: formData,
        });

        const data = await response.json();

        setTranscript(data.originalText || "");
        setTranslated(data.translatedText || "");

        const audioSrc = `data:audio/mp3;base64,${data.audio}`;
        setAudioURL(audioSrc);

      } catch (err) {
        console.error(err);
        alert("Error processing audio");
      }

      setProcessing(false);
    };

    mediaRecorder.start();
    setRecording(true);
  };

  const stopRecording = () => {
    mediaRecorderRef.current.stop();
    setRecording(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 to-black text-white flex flex-col items-center justify-center p-6">

      {/* Title */}
      <h1 className="text-4xl font-bold mb-8 tracking-wide">
        🎤 AI Voice Dubber
      </h1>

      {/* Card */}
      <div className="bg-white/10 backdrop-blur-lg p-8 rounded-2xl shadow-2xl w-full max-w-xl text-center">

        {/* Buttons */}
        {!recording ? (
          <button
            onClick={startRecording}
            className="px-6 py-3 bg-green-500 hover:bg-green-600 rounded-full font-semibold transition"
          >
            🎙 Start Recording
          </button>
        ) : (
          <button
            onClick={stopRecording}
            className="px-6 py-3 bg-red-500 hover:bg-red-600 rounded-full font-semibold transition"
          >
            ⏹ Stop Recording
          </button>
        )}

        {/* Processing */}
        {processing && (
          <p className="mt-4 text-yellow-400 animate-pulse">
            ⏳ Processing AI... Please wait...
          </p>
        )}

        {/* Transcription */}
        {transcript && (
          <div className="mt-6 text-left bg-black/40 p-4 rounded-lg">
            <h3 className="text-lg font-semibold mb-2">📝 Transcription</h3>
            <p className="text-gray-300">{transcript}</p>
          </div>
        )}

        {/* Translation (ONLY PRINT — no extra logic touched) */}
        {translated && (
          <div className="mt-6 text-left bg-black/40 p-4 rounded-lg">
            <h3 className="text-lg font-semibold mb-2">🌍 Translation</h3>
            <p className="text-blue-300">{translated}</p>
          </div>
        )}

        {/* Audio */}
        {audioURL && (
          <div className="mt-6">
            <h3 className="text-lg font-semibold mb-3">
              🔊 AI Voice Output
            </h3>
            <audio
              controls
              src={audioURL}
              className="w-full rounded-lg"
            ></audio>
          </div>
        )}

      </div>
    </div>
  );
}
