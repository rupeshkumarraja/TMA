import { reactive } from "vue";
import { api } from "./api";

// Tiny reactive store; role is mirrored in localStorage so a refresh keeps the UI state.
// (The backend session cookie is the real authority; every API call is re-checked server-side.)
export const auth = reactive({
  user: JSON.parse(localStorage.getItem("user") || "null"),
});

export function setUser(u) {
  auth.user = u;
  u ? localStorage.setItem("user", JSON.stringify(u)) : localStorage.removeItem("user");
}

export async function login(username, password) {
  const u = await api("/auth/login", { method: "POST", body: { username, password } });
  setUser(u);
  return u;
}

export async function logout() {
  try { await api("/auth/logout", { method: "POST" }); } catch (e) { /* ignore */ }
  setUser(null);
}

export const homeFor = (role) => ({ admin: "/admin", staff: "/staff", user: "/user" }[role] || "/login");
