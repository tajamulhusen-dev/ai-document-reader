import { useState } from "react";

interface Props {
  upload: (file: File) => Promise<void>;
  loading: boolean;
  error: string;
}

export default function UploadPanel({ upload, loading, error }: Props) {
  const [file, setFile] = useState<File | null>(null);

  async function onUpload() {
    if (!file) return;
    await upload(file);
  }

  return (
    <div className="upload">
      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files?.[0] ?? null)}
      />

      <button disabled={loading || !file} onClick={onUpload}>
        {loading ? "Uploading..." : "Upload"}
      </button>

      {file && <span>{file.name}</span>}
      {error && <p className="error">{error}</p>}
    </div>
  );
}
