import "./App.css";

import UploadPanel from "./components/UploadPanel";
import ChatPanel from "./components/ChatPanel";
import useDocument from "./hooks/useDocument";
import DocumentText from "./components/DocumentText";

export default function App() {
  const document = useDocument();

  return (
    <div className="app">
      <header>
        <h1>AI PDF Reader</h1>
      </header>

      <UploadPanel
        upload={document.upload}
        loading={document.loading}
        error={document.error}
      />

      {document.documentId && (
        <div className="content">
          <DocumentText text={document.documentText} />
          <ChatPanel documentId={document.documentId} />
        </div>
      )}
    </div>
  );
}
