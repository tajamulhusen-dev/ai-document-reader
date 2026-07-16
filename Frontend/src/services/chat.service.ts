import api from "./api";

export function askQuestion(id: string, question: string) {
  return api.post(`/documents/${id}/ask`, {
    question,
  });
}

export function getHistory(id: string) {
  return api.get(`/documents/${id}/history`);
}
