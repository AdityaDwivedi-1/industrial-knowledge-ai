import { useState } from "react";
import { ToastProvider, useToast } from "./components/common/Toast";
import LoginPage from "./components/auth/LoginPage";
import Sidebar from "./components/layout/Sidebar";
import Topbar from "./components/layout/Topbar";
import DashboardPage from "./components/dashboard/DashboardPage";
import ChatPage from "./components/chat/ChatPage";
import DocumentsPage from "./components/documents/DocumentsPage";
import TimelinePage from "./components/timeline/TimelinePage";
import UploadPage from "./components/upload/UploadPage";
import KnowledgeGraphPage from "./components/knowledge-graph/knowledgeGraphPage";

const PAGES = {
  dashboard: { title: "Overview", subtitle: "INDUS Refinery knowledge base at a glance", Component: DashboardPage },
  chat: { title: "Ask Engineer Copilot", subtitle: "Cross-document RAG with source citations", Component: ChatPage },
  documents: { title: "Documents", subtitle: "148 documents across 10 assets", Component: DocumentsPage },
  timeline: { title: "Timeline", subtitle: "Maintenance and event history by asset", Component: TimelinePage },
  graph: { title: "Knowledge Graph", subtitle: "Entities and relationships extracted from documents", Component: KnowledgeGraphPage },
  upload: { title: "Upload", subtitle: "Ingest new documents into the knowledge base", Component: UploadPage },
};

function AuthedApp({ onLogout }) {
  const [active, setActive] = useState("dashboard");
  const { title, subtitle, Component } = PAGES[active];

  return (
    <div className="h-screen w-screen flex bg-ink grid-texture">
      <Sidebar active={active} onNavigate={setActive} onLogout={onLogout} />
      <div className="flex-1 flex flex-col min-w-0">
        <Topbar title={title} subtitle={subtitle} />
        <main className="flex-1 overflow-y-auto">
          <Component />
        </main>
      </div>
    </div>
  );
}

function AppShell() {
  const [user, setUser] = useState(null);
  const showToast = useToast();

  if (!user) {
    return (
      <LoginPage
        onLogin={(u) => {
          setUser(u);
          showToast(`Welcome back, ${u.email}`, "success");
        }}
      />
    );
  }

  return <AuthedApp onLogout={() => setUser(null)} />;
}

export default function App() {
  return (
    <ToastProvider>
      <AppShell />
    </ToastProvider>
  );
}