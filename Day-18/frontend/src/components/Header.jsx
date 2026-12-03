function Header({ backendStatus }) {
  return (
    <header className="app-header">
      <div className="brand">
        <div className="brand-icon">V</div>

        <div>
          <h1>VisionAI</h1>
          <p>Object Detection Studio</p>
        </div>
      </div>

      <div className="header-right">
        <span
          className={`status-indicator ${
            backendStatus === "Connected" ? "online" : "offline"
          }`}
        />

        <span className="status-text">
          {backendStatus === "Connected"
            ? "Backend Connected"
            : backendStatus === "Checking"
              ? "Connecting..."
              : "Backend Offline"}
        </span>
      </div>
    </header>
  );
}

export default Header;
