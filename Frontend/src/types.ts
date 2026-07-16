export interface UploadResponse {
  document_id: string;
  filename: string;
  text: string;
}

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
}
