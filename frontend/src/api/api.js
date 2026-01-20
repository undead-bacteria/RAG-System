const API = "http://localhost:8000";

export async function uploadFile(file) {
  const form = new FormData();
  form.append("file", file);
  const res = await fetch(`${API}/upload`, {
    method: "POST",
    body: form,
  });
  if (!res.ok) throw new Error("Upload failed");
}

export async function askQuestion(question) {
  const res = await fetch(
    `${API}/chat?question=${encodeURIComponent(question)}`,
    {
      method: "POST",
    },
  );
  if (!res.ok) throw new Error("Chat failed");
  return res.json();
}
