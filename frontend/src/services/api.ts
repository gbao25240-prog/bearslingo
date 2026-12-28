const BASE = import.meta.env.VITE_API_URL ?? '/api/v1'
export class ApiError extends Error { constructor(public status: number, message: string) { super(message) } }
export async function api<T = { message: string }>(path: string, method = 'GET', body?: unknown): Promise<T> {
  const r = await fetch(BASE + path, { method, credentials: 'include', headers: body ? { 'Content-Type': 'application/json' } : {}, body: body ? JSON.stringify(body) : undefined })
    .catch(() => { throw new ApiError(0, 'Không kết nối được máy chủ.') })
  const data = await r.json().catch(() => ({}))
  if (r.status === 401 && !path.startsWith('/auth/')) dispatchEvent(new Event('session-expired'))
  if (!r.ok) throw new ApiError(r.status, typeof data.detail === 'string' ? data.detail : r.status >= 500 ? 'Không kết nối được máy chủ. Hãy kiểm tra backend đang chạy.' : 'Dữ liệu không hợp lệ. Hãy kiểm tra lại.')
  return data as T
}
export const getHealth = () => api<{ status: string }>('/health')
