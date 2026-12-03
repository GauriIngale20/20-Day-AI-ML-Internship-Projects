import { useEffect, useState } from "react";

import Header from "./components/Header";
import ImageUpload from "./components/ImageUpload";
import ImagePreview from "./components/ImagePreview";
import DetectionResults from "./components/DetectionResults";
import StatsCards from "./components/StatsCards";

import {
  checkBackendHealth,
  detectObjects,
} from "./services/api";

function App() {
  const [backendStatus, setBackendStatus] = useState("Checking");
  const [imageFile, setImageFile] = useState(null);
  const [result, setResult] = useState(null);
  const [isDetecting, setIsDetecting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;

    async function checkConnection() {
      try {
        await checkBackendHealth();
        if (active) setBackendStatus("Connected");
      } catch {
        if (active) setBackendStatus("Offline");
      }
    }

    checkConnection();

    return () => {
      active = false;
    };
  }, []);

  function handleImageSelect(file) {
    setImageFile(file);
    setResult(null);
    setError("");
  }

  function handleRemoveImage() {
    setImageFile(null);
    setResult(null);
    setError("");
  }

  async function handleDetection() {
    if (!imageFile) return;

    setIsDetecting(true);
    setError("");
    setResult(null);

    try {
      const detectionResult = await detectObjects(imageFile);
      setResult(detectionResult);
    } catch (err) {
      setError(err.message || "Something went wrong.");
    } finally {
      setIsDetecting(false);
    }
  }

  return (
    <div className="app redesigned-app">
      <aside className="sidebar">
        <div className="sidebar-brand">
          <div className="brand-icon">V</div>
          <div>
            <h2>VisionAI</h2>
            <span>Computer Vision Studio</span>
          </div>
        </div>

        <div className="sidebar-label">WORKSPACE</div>

        <nav className="sidebar-nav">
          <a href="#dashboard" className="nav-item active">
            <span>▦</span>
            Dashboard
          </a>

          <a href="#detection" className="nav-item">
            <span>◎</span>
            Object Detection
          </a>

          <a href="#results" className="nav-item">
            <span>▤</span>
            Detection Results
          </a>
        </nav>

        <div className="sidebar-bottom">
          <div className="sidebar-model">
            <span className="model-dot" />
            <div>
              <strong>YOLOv8 Model</strong>
              <small>AI Engine Active</small>
            </div>
          </div>
          <p>VisionAI v1.0.0</p>
        </div>
      </aside>

      <div className="main-panel">
        <Header backendStatus={backendStatus} />

        <main className="dashboard redesigned-dashboard" id="dashboard">
          <div className="dashboard-topline">
            <div>
              <span className="eyebrow">COMPUTER VISION PLATFORM</span>
              <h1>Object Detection Dashboard</h1>
              <p>
                Upload an image, detect objects and explore AI-powered
                visual insights.
              </p>
            </div>

            <div className="engine-status">
              <span className="model-dot" />
              YOLOv8 Engine
            </div>
          </div>

          <section className="welcome-banner">
            <div>
              <span>AI-POWERED IMAGE ANALYSIS</span>
              <h2>Turn images into intelligent insights.</h2>
              <p>
                Detect, identify and analyze objects in your images
                using your trained YOLO model.
              </p>
            </div>

            <div className="banner-visual">
              <div className="scan-frame">
                <span>AI</span>
                <small>VISION</small>
              </div>
            </div>
          </section>

          <section className="workspace redesigned-workspace" id="detection">
            <div className="section-heading">
              <div>
                <span className="section-kicker">ANALYSIS WORKSPACE</span>
                <h2>Start a new detection</h2>
                <p>Choose an image to begin your analysis.</p>
              </div>
            </div>

            <div className="workspace-grid">
              <div className="workspace-main">
                {!imageFile ? (
                  <ImageUpload
                    onImageSelect={handleImageSelect}
                    disabled={isDetecting}
                  />
                ) : (
                  <ImagePreview
                    imageFile={imageFile}
                    onDetect={handleDetection}
                    onRemove={handleRemoveImage}
                    isDetecting={isDetecting}
                  />
                )}

                {isDetecting && (
                  <div className="loading-message">
                    <div className="loader" />
                    <p>Analyzing image with YOLOv8...</p>
                  </div>
                )}

                {error && (
                  <div className="error-message">
                    <strong>Detection Error</strong>
                    <p>{error}</p>
                  </div>
                )}
              </div>

              <aside className="workspace-aside">
                <div className="info-card">
                  <span className="info-icon">◈</span>
                  <h3>AI Detection</h3>
                  <p>
                    Automatically identify supported objects and
                    visualize their locations.
                  </p>
                </div>

                <div className="info-card">
                  <span className="info-icon">◷</span>
                  <h3>Fast Processing</h3>
                  <p>
                    Get object labels, confidence scores and
                    processing time.
                  </p>
                </div>

                <div className="supported-card">
                  <strong>Supported formats</strong>
                  <div className="format-tags">
                    <span>JPG</span>
                    <span>PNG</span>
                    <span>WEBP</span>
                  </div>
                  <small>Maximum image size: 10 MB</small>
                </div>
              </aside>
            </div>
          </section>

          {result && (
            <section className="results-workspace" id="results">
              <div className="results-heading">
                <div>
                  <span className="section-kicker">AI ANALYTICS</span>
                  <h2>Detection Overview</h2>
                  <p>Your image analysis is complete.</p>
                </div>

                <span className="result-badge">Completed</span>
              </div>

              <StatsCards result={result} />
              <DetectionResults result={result} />
            </section>
          )}

          <footer className="app-footer">
            <p>© 2026 VisionAI · Object Detection Studio</p>
            <span>Powered by YOLOv8 and FastAPI</span>
          </footer>
        </main>
      </div>
    </div>
  );
}

export default App;

