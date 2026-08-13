import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyzeAudio = async () => {
    if (!file) {
      alert("Please select an audio file first.");
      return;
    }

    setLoading(true);
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      setResult(data);
    } catch (error) {
      alert("Backend connection failed. Make sure FastAPI is running.");
    }

    setLoading(false);
  };

  return (
    <div className="app">
      <header>
        <h1>AI Voice Detector</h1>
        <p>Detect whether a voice is AI-generated or human.</p>
      </header>

      <main>
        <div className="card">
          <h2>Upload Audio</h2>

          <input
            type="file"
            accept="audio/*"
            onChange={(e) => {
              setFile(e.target.files[0]);
              setResult(null);
            }}
          />

          {file && <p className="filename">Selected: {file.name}</p>}

          <button onClick={analyzeAudio} disabled={loading}>
            {loading ? "Analyzing..." : "Analyze Voice"}
          </button>
        </div>

        {result && (
          <div className="card result">
            <h2>Detection Result</h2>

            <div className="prediction">
              {result.prediction}
            </div>

            <p>Confidence: {result.confidence}%</p>

            <div className="progress">
              <div
                className="progress-bar"
                style={{ width: `${result.confidence}%` }}
              />
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;