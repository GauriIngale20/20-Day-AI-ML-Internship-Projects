import { useRef, useState } from "react";

function ImageUpload({ onImageSelect, disabled }) {
  const inputRef = useRef(null);
  const [isDragging, setIsDragging] = useState(false);
  const [error, setError] = useState("");

  const allowedTypes = ["image/jpeg", "image/png", "image/webp"];
  const maxSize = 10 * 1024 * 1024;

  function validateFile(file) {
    setError("");

    if (!file) return;

    if (!allowedTypes.includes(file.type)) {
      setError("Please upload a JPG, PNG or WEBP image.");
      return;
    }

    if (file.size > maxSize) {
      setError("Image size must be less than 10 MB.");
      return;
    }

    onImageSelect(file);
  }

  function handleDrop(event) {
    event.preventDefault();
    setIsDragging(false);

    if (disabled) return;

    const file = event.dataTransfer.files[0];
    validateFile(file);
  }

  return (
    <section className="upload-section">
      <div
        className={`upload-area ${isDragging ? "drag-active" : ""}`}
        onDragOver={(event) => {
          event.preventDefault();
          if (!disabled) setIsDragging(true);
        }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={handleDrop}
      >
        <div className="upload-icon">↑</div>

        <h3>Upload your image</h3>

        <p>
          Drag and drop your image here, or browse files
        </p>

        <button
          type="button"
          className="browse-button"
          onClick={() => inputRef.current?.click()}
          disabled={disabled}
        >
          Browse Image
        </button>

        <input
          ref={inputRef}
          type="file"
          accept=".jpg,.jpeg,.png,.webp"
          hidden
          onChange={(event) => {
            validateFile(event.target.files?.[0]);
            event.target.value = "";
          }}
          disabled={disabled}
        />

        <span className="upload-hint">
          JPG, PNG, WEBP · Maximum 10 MB
        </span>
      </div>

      {error && <p className="upload-error">{error}</p>}
    </section>
  );
}

export default ImageUpload;
