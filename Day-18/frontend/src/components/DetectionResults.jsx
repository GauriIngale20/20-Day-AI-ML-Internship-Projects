function DetectionResults({ result }) {
  if (!result) return null;

  const detections = result.detections || [];

  return (
    <section className="results-section">
      <div className="section-heading">
        <div>
          <h2>Detection Results</h2>
          <p>AI-powered object detection analysis</p>
        </div>

        <span className="result-badge">Completed</span>
      </div>

      <div className="result-image-container">
        <img
          src={result.annotated_image}
          alt="YOLO object detection results"
        />
      </div>

      <a
        href={result.annotated_image}
        download="visionai-detected-image.jpg"
        className="download-button"
      >
        Download Annotated Image
      </a>

      <div className="section-heading">
        <div>
          <h3>Detected Objects</h3>
          <p>
            {result.total_objects} object(s) identified
          </p>
        </div>
      </div>

      {detections.length > 0 ? (
        <div className="detection-list">
          {detections.map((item, index) => (
            <div className="detection-item" key={index}>
              <div className="detection-info">
                <span className="detection-number">
                  {index + 1}
                </span>

                <strong>{item.class_name}</strong>
              </div>

              <span className="confidence-value">
                {item.confidence_percent.toFixed(2)}%
              </span>
            </div>
          ))}
        </div>
      ) : (
        <div className="empty-results">
          <h3>No objects detected</h3>
          <p>
            No supported objects were detected in this image.
            Try another image or a clearer photograph.
          </p>
        </div>
      )}
    </section>
  );
}

export default DetectionResults;
