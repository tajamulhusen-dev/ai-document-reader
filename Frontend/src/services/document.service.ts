import api from "./api";

export function getDocument(id: string) {
  return api.get(`/documents/${id}`);
}

export function uploadDocument(formData: FormData) {
  return api.post("/documents/upload", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });
}
