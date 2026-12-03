import { createRouter, createWebHistory } from "vue-router";
import Login from "./components/Login.vue";
import AdminDashboard from "./components/AdminDashboard.vue";
import StaffDashboard from "./components/StaffDashboard.vue";
import UserDashboard from "./components/UserDashboard.vue";
import { auth, homeFor } from "./auth";

const routes = [
  { path: "/", redirect: "/login" },
  { path: "/login", component: Login },
  { path: "/admin", component: AdminDashboard, meta: { role: "admin" } },
  { path: "/staff", component: StaffDashboard, meta: { role: "staff" } },
  { path: "/user", component: UserDashboard, meta: { role: "user" } },
];

const router = createRouter({ history: createWebHistory(), routes });

// Route guard: must be logged in, and the role must match the page.
router.beforeEach((to) => {
  const u = auth.user;
  if (to.path === "/login") return u ? homeFor(u.role) : true;
  if (to.meta.role) {
    if (!u) return "/login";
    if (u.role !== to.meta.role) return homeFor(u.role);
  }
  return true;
});

export default router;
