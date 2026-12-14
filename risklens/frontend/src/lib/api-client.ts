// Fetch wrapper -- injects auth header from the stored Firebase-auth-issued JWT.
const API_URL = process.env.NEXT_PUBLIC_API_URL;

export async function apiClient(path: string, options: RequestInit = {}) {
  const token = typeof window !== "undefined" ? localStorage.getItem("risklens_token") : null;
  const headers = {
    "Content-Type": "application/json",
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...options.headers,
  };
  const res = await fetch(`${API_URL}${path}`, { ...options, headers });
  if (!res.ok) throw new Error(`API error ${res.status}`);
  return res.json();
}
