<template>
  <div class="row justify-content-center">
    <div class="col-12 col-md-6 col-lg-4">
      <ul class="nav nav-pills nav-fill mb-3">
        <li class="nav-item"><a class="nav-link" :class="{ active: mode === 'login' }" href="#" @click.prevent="mode = 'login'">Login</a></li>
        <li class="nav-item"><a class="nav-link" :class="{ active: mode === 'register' }" href="#" @click.prevent="mode = 'register'">Register</a></li>
      </ul>

      <div v-if="err" class="alert alert-danger">{{ err }}</div>
      <div v-if="ok" class="alert alert-success">{{ ok }}</div>

      <form v-if="mode === 'login'" @submit.prevent="doLogin">
        <div class="mb-3"><label class="form-label">Username or email</label>
          <input v-model="f.username" class="form-control" required></div>
        <div class="mb-3"><label class="form-label">Password</label>
          <input v-model="f.password" type="password" class="form-control" required></div>
        <button class="btn btn-success w-100">Login</button>
        <small class="text-muted d-block mt-2">Admin and staff accounts are created by the admin.</small>
      </form>

      <form v-else @submit.prevent="doRegister">
        <div class="mb-3"><label class="form-label">Full name</label>
          <input v-model="r.full_name" class="form-control" required maxlength="120"></div>
        <div class="mb-3"><label class="form-label">Username</label>
          <input v-model="r.username" class="form-control" required minlength="3" maxlength="80"></div>
        <div class="mb-3"><label class="form-label">Email</label>
          <input v-model="r.email" type="email" class="form-control" required></div>
        <div class="mb-3"><label class="form-label">Phone</label>
          <input v-model="r.phone" class="form-control" pattern="[0-9+ ]{7,15}" title="7-15 digits"></div>
        <div class="mb-3"><label class="form-label">Password</label>
          <input v-model="r.password" type="password" class="form-control" required minlength="6"></div>
        <button class="btn btn-success w-100">Create account</button>
      </form>
    </div>
  </div>
</template>

<script>
import { api } from "../api";
import { login, homeFor } from "../auth";
export default {
  data: () => ({
    mode: "login", err: "", ok: "",
    f: { username: "", password: "" },
    r: { full_name: "", username: "", email: "", phone: "", password: "" },
  }),
  methods: {
    async doLogin() {
      this.err = "";
      try { const u = await login(this.f.username, this.f.password); this.$router.push(homeFor(u.role)); }
      catch (e) { this.err = e.message; }
    },
    async doRegister() {
      this.err = this.ok = "";
      try {
        await api("/auth/register", { method: "POST", body: this.r });
        this.ok = "Account created. Please log in.";
        this.f.username = this.r.username; this.mode = "login";
      } catch (e) { this.err = e.message; }
    },
  },
};
</script>
