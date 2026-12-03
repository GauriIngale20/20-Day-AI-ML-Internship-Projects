import { useEffect, useState } from "react";

function ImagePreview({ imageFile, onDetect, onRemove, isDetecting }) {
  const [imageUrl, setImageUrl] = useState("");

  useEffect(() => {
    if (!imageFile) {
      setImageUrl("");
      return;
    }

    const url = URL.createObjectURL(imageFile);
    setImageUrl(url);

    return () => {
      URL.revokeObjectURL(url);
    };
  }, [imageFile]);

  if (!imageFile) return null;

  return (
    <section className="preview-section">
      <div className="section-heading">
        <div>
          <h2>Image Preview</h2>
          <p>Review your uploaded image before detection.</p>
        </div>

        <button
          className="remove-button"
          onClick={onRemove}
          disabled={isDetecting}
        >
          Remove
        </button>
      </div>

      <div className="preview-image-container">
        {imageUrl && (
          <img src={imageUrl} alt="Uploaded preview" />
        )}
      </div>

      <div className="file-details">
        <span>{imageFile.name}</span>
        <span>{(imageFile.size / (1024 * 1024)).toFixed(2)} MB</span>
      </div>

      <button
        className="detect-button"
        onClick={onDetect}
        disabled={isDetecting}
      >
        {isDetecting ? "Detecting Objects..." : "Detect Objects"}
      </button>
    </section>
  );
}

export default ImagePreview;

