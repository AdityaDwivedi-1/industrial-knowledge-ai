import { useState } from "react";
import { LogIn } from "lucide-react";

export default function LoginPage({ onLogin }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  function handleSubmit(e) {
    e.preventDefault();
    if (!email || !password) {
      setError("Enter both email and password");
      return;
    }
    setLoading(true);
    setError("");
    // TODO: replace with real POST /api/auth/login once backend is ready
    setTimeout(() => {
      setLoading(false);
      onLogin({ email });
    }, 600);
  }

  return (
    <div className="h-screen w-screen flex items-center justify-center bg-ink grid-texture">
      <div className="w-full max-w-sm border border-line bg-panel rounded-lg p-8">
        <div className="flex items-center gap-2 mb-1">
          <div className="w-2 h-2 rounded-full bg-signal pulse-dot" />
          <span className="tag-mono text-[11px] text-muted uppercase tracking-widest">Indus Mind</span>
        </div>
        <h1 className="text-xl font-semibold mb-6">Engineer Copilot Login</h1>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-xs text-muted block mb-1.5">Email</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="engineer@indusrefinery.com"
              className="w-full bg-panel-2 border border-line rounded-md px-3 py-2.5 text-sm outline-none focus:border-steel/60 placeholder:text-muted"
            />
          </div>
          <div>
            <label className="text-xs text-muted block mb-1.5">Password</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              className="w-full bg-panel-2 border border-line rounded-md px-3 py-2.5 text-sm outline-none focus:border-steel/60 placeholder:text-muted"
            />
          </div>

          {error && <p className="text-xs text-critical">{error}</p>}

          <button
            type="submit"
            disabled={loading}
            className="w-full flex items-center justify-center gap-2 bg-signal text-ink font-medium rounded-md py-2.5 text-sm hover:bg-signal/90 transition-colors disabled:opacity-50"
          >
            <LogIn size={15} />
            {loading ? "Signing in…" : "Sign in"}
          </button>
        </form>
      </div>
    </div>
  );
}