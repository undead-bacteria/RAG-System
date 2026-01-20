import { useState, useRef, useEffect } from "react";
import { askQuestion } from "../api/api";

export default function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function sendMessage() {
    if (!input.trim() || loading) return;

    const text = input;
    setInput("");
    setLoading(true);

    setMessages((prev) => [...prev, { role: "user", text }]);

    try {
      const res = await askQuestion(text);
      setMessages((prev) => [...prev, { role: "assistant", text: res.answer }]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: "Failed to generate response." },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="chat-wrapper">
      <div className="chat-header">
        <h3>Document Chat</h3>
        <span>Ask questions based on the uploaded file</span>
      </div>

      <div className="chat-body">
        {messages.length === 0 && (
          <div className="chat-empty">
            Upload a document and ask your first question.
          </div>
        )}

        {messages.map((m, i) => (
          <div key={i} className={`chat-message ${m.role}`}>
            {m.text}
          </div>
        ))}

        {loading && (
          <div className="chat-message assistant typing">Thinking…</div>
        )}

        <div ref={bottomRef} />
      </div>

      <div className="chat-footer">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type your question…"
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          disabled={loading}
        />
        <button onClick={sendMessage} disabled={loading}>
          Send
        </button>
      </div>
    </div>
  );
}
