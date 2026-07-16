import { useEffect, useRef, useState } from "react";
import { askQuestion, getHistory } from "../services/chat.service";
import ChatMessage from "./ChatMessage";
import type { ChatMessage as Message } from "../types";


interface Props {
  documentId: string;
}

export default function ChatPanel({ documentId }: Props) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    loadHistory();
  }, [documentId]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  async function loadHistory() {
    try {
      const { data } = await getHistory(documentId);
      setMessages(data);
    } catch(err) {
      console.error(err);
      setError("Failed to load chat history.");
    }
  }

  async function sendQuestion() {
    if (!question.trim()) return;

    const userMessage: Message = {
      role: "user",
      content: question,
    };
    setMessages((prev) => [...prev, userMessage]);

    setQuestion("");
    setLoading(true);
    setError("");

    try {
      const { data } = await askQuestion(documentId, question);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.answer,
        },
      ]);
    } catch(err) {
      console.error(err);
      setError("Failed to generate response.");
    } finally {
      setLoading(false);
    }
  }

  function onKeyDown(e: React.KeyboardEvent) {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendQuestion();
    }
  }

  return (
    <div className="chat">
      <h2>Chat</h2>

      <div className="messages">
        {messages.map((message, index) => (
          <ChatMessage key={index} message={message} />
        ))}

        {loading && <p>AI is thinking...</p>}

        <div ref={bottomRef} />
      </div>

      {error && <p className="error">{error}</p>}

      <div className="input-area">
        <textarea
          rows={3}
          value={question}
          disabled={loading}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={onKeyDown}
          placeholder="Ask a question about the document..."
        />

        <button disabled={loading} onClick={sendQuestion}>
          Send
        </button>
      </div>
    </div>
  );
}
