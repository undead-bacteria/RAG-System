import { useState } from "react";
import FileUpload from "./components/Upload";
import Chat from "./components/Chat";
import "./index.css";

export default function App() {
  const [fileName, setFileName] = useState(null);

  return (
    <div className="app">
      <header>
        <h1>Document Q&A</h1>
        <p>Upload a document and ask questions using AI</p>
      </header>

      {!fileName ? (
        <FileUpload onSuccess={setFileName} />
      ) : (
        <>
          <div className="uploaded">Uploaded: {fileName}</div>
          <Chat />
        </>
      )}
    </div>
  );
}
