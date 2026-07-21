// Thin API layer. Every function currently resolves from mock data.
// When the FastAPI backend is ready, replace the body of each function
// with a real fetch() call — components should not need to change,
// since they only depend on the shape returned here.
//
// Example real implementation:
// export async function sendChatQuery(query) {
//   const res = await fetch(`${BASE_URL}/api/chat`, {
//     method: "POST",
//     headers: { "Content-Type": "application/json" },
//     body: JSON.stringify({ query }),
//   });
//   if (!res.ok) throw new Error("Chat request failed");
//   return res.json();
// }

import {
  ASSETS,
  DOCUMENTS,
  SAMPLE_RCA_RESPONSE,
  TIMELINE_BY_ASSET,
  DASHBOARD_STATS,
} from "../mock/data";

const BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";
const delay = (ms) => new Promise((r) => setTimeout(r, ms));

export async function fetchAssets() {
  await delay(200);
  return ASSETS;
}

export async function fetchDocuments({ asset, type } = {}) {
  await delay(250);
  return DOCUMENTS.filter(
    (d) =>
      (!asset || asset === "ALL" || d.asset === asset || d.asset === "ALL") &&
      (!type || type === "ALL" || d.type === type)
  );
}

export async function fetchTimeline(assetId) {
  await delay(200);
  return TIMELINE_BY_ASSET[assetId] || [];
}

export async function fetchDashboardStats() {
  await delay(150);
  return DASHBOARD_STATS;
}

export async function sendChatQuery(query) {
  await delay(900);
  // Any query returns the same canned RCA trace for this demo build.
  return { ...SAMPLE_RCA_RESPONSE, query };
}

export async function uploadDocument(file) {
  await delay(600);
  return { id: `doc-${Date.now()}`, title: file?.name || "Untitled", status: "processed" };
}
