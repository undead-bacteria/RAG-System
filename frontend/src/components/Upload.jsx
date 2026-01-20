import { useState } from "react";
import { uploadFile } from "../api/api";

export default function FileUpload({ onSuccess }) {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function handleChange(e) {
    const file = e.target.files[0];
    if (!file) return;

    setLoading(true);
    setError(null);
    try {
      await uploadFile(file);
      onSuccess(file.name);
    } catch {
      setError("File upload failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="card">
      <h3>Upload Document</h3>
      <input type="file" accept=".pdf,.txt,.md" onChange={handleChange} />
      {loading && <p>Uploading...</p>}
      {error && <p className="error">{error}</p>}
    </div>
  );
}
