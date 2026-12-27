const BASE = import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api/v1'
export async function getHealth(): Promise<{ status: string }> {
  const r = await fetch(`${BASE}/health`)
  if (!r.ok) throw new Error(`HTTP ${r.status}`)
  return r.json()
}
