import { useState } from "react";
import { uploadDocument } from "../services/document.service";


export default function useDocument() {
  const [documentId, setDocumentId] = useState("");
  const [documentText, setDocumentText] = useState("");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function upload(file: File) {
    setLoading(true);
    setError("");

    try {
      const formData = new FormData();
      formData.append("file", file);
      const { data } = await uploadDocument(formData);

      console.log("upload response:", data);
      setDocumentId(data.document_id);
      setDocumentText(data.text);
    } catch (err) {
      console.error(err);
      setError("Failed to upload document.");
    } finally {
      setLoading(false);
    }
  }

  function clear() {
    setDocumentId("");
    setDocumentText("");
    setError("");
  }

  return {
    documentId,
    documentText,
    loading,
    error,
    upload,
    clear,
  };
}
