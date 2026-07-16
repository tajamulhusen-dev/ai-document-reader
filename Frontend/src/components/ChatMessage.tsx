import type { ChatMessage as Message } from "../types";

interface Props {
  message: Message;
}

export default function ChatMessage({ message }: Props) {
  return (
    <div className={`message ${message.role}`}>
      <strong>{message.role === "user" ? "You" : "AI"}</strong>
      <p>{message.content}</p>
    </div>
  );
}
