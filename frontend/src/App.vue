<template>
  <nav class="navbar navbar-dark bg-success">
    <div class="container">
      <span class="navbar-brand mb-0 h1">Trekking Management</span>
      <div v-if="auth.user" class="text-white">
        {{ auth.user.full_name || auth.user.username }} ({{ auth.user.role }})
        <button class="btn btn-sm btn-light ms-2" @click="out">Logout</button>
      </div>
    </div>
  </nav>
  <main class="container py-4"><router-view /></main>
</template>

<script>
import { auth, logout } from "./auth";
export default {
  data: () => ({ auth }),
  methods: { async out() { await logout(); this.$router.push("/login"); } },
};
</script>
