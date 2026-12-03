<template>
  <div class="row g-3 mb-4">
    <div v-for="(label, key) in cards" :key="key" class="col-6 col-md-3">
      <div class="card text-center shadow-sm"><div class="card-body">
        <div class="display-6">{{ stats[key] ?? "–" }}</div><div class="text-muted">{{ label }}</div>
      </div></div>
    </div>
  </div>

  <div v-if="err" class="alert alert-danger">{{ err }}</div>
  <input v-model="q" class="form-control mb-3" placeholder="Search treks / staff / users" @input="loadAll">

  <ul class="nav nav-tabs mb-3">
    <li v-for="t in tabs" :key="t" class="nav-item">
      <a class="nav-link" :class="{ active: tab === t }" href="#" @click.prevent="tab = t">{{ t }}</a>
    </li>
  </ul>

  <!-- TREKS -->
  <div v-if="tab === 'Treks'">
    <form class="row g-2 mb-3" @submit.prevent="createTrek">
      <div class="col-md-3"><input v-model="nt.name" class="form-control" placeholder="Name" required></div>
      <div class="col-md-2"><input v-model="nt.location" class="form-control" placeholder="Location" required></div>
      <div class="col-md-2"><select v-model="nt.difficulty" class="form-select" required>
        <option value="" disabled>Difficulty</option><option>Easy</option><option>Moderate</option><option>Hard</option></select></div>
      <div class="col-md-1"><input v-model="nt.duration_days" type="number" min="1" class="form-control" placeholder="Days" required></div>
      <div class="col-md-1"><input v-model="nt.available_slots" type="number" min="0" class="form-control" placeholder="Slots" required></div>
      <div class="col-md-2"><input v-model="nt.start_date" type="date" class="form-control"></div>
      <div class="col-md-1"><button class="btn btn-success w-100">Add</button></div>
    </form>
    <div class="table-responsive"><table class="table align-middle">
      <thead><tr><th>Name</th><th>Location</th><th>Diff.</th><th>Slots</th><th>Status</th><th>Staff</th><th></th></tr></thead>
      <tbody><tr v-for="t in treks" :key="t.id">
        <td>{{ t.name }}</td><td>{{ t.location }}</td><td>{{ t.difficulty }}</td><td>{{ t.available_slots }}</td>
        <td><select class="form-select form-select-sm" :value="t.status" @change="setTrek(t, { status: $event.target.value })">
          <option v-for="s in statuses" :key="s">{{ s }}</option></select></td>
        <td><select class="form-select form-select-sm" :value="t.assigned_staff_id || ''" @change="assign(t, $event.target.value)">
          <option value="">— assign —</option><option v-for="s in staff" :key="s.id" :value="s.id">{{ s.name }}</option></select></td>
        <td><button class="btn btn-sm btn-outline-danger" @click="delTrek(t)">Delete</button></td>
      </tr></tbody></table></div>
  </div>

  <!-- STAFF -->
  <div v-if="tab === 'Staff'">
    <form class="row g-2 mb-3" @submit.prevent="addStaff">
      <div class="col-md-2"><input v-model="ns.name" class="form-control" placeholder="Name" required></div>
      <div class="col-md-2"><input v-model="ns.username" class="form-control" placeholder="Username" required></div>
      <div class="col-md-3"><input v-model="ns.email" type="email" class="form-control" placeholder="Email" required></div>
      <div class="col-md-2"><input v-model="ns.contact" class="form-control" placeholder="Contact"></div>
      <div class="col-md-2"><input v-model="ns.password" type="password" minlength="6" class="form-control" placeholder="Password" required></div>
      <div class="col-md-1"><button class="btn btn-success w-100">Add</button></div>
    </form>
    <table class="table"><thead><tr><th>Name</th><th>Contact</th><th>Status</th><th></th></tr></thead>
      <tbody><tr v-for="s in staff" :key="s.id"><td>{{ s.name }}</td><td>{{ s.contact }}</td><td>{{ s.status }}</td>
        <td><button class="btn btn-sm btn-outline-warning me-1" @click="setUser(s.user_id, { is_active: s.status !== 'Active' })">
              {{ s.status === 'Active' ? 'Deactivate' : 'Activate' }}</button>
            <button class="btn btn-sm btn-outline-danger" @click="setUser(s.user_id, { is_blacklisted: !s.blacklisted })">
              {{ s.blacklisted ? 'Unblacklist' : 'Blacklist' }}</button></td></tr></tbody></table>
  </div>

  <!-- USERS -->
  <div v-if="tab === 'Users'">
    <table class="table"><thead><tr><th>Username</th><th>Email</th><th>State</th><th></th></tr></thead>
      <tbody><tr v-for="u in users" :key="u.id"><td>{{ u.username }}</td><td>{{ u.email }}</td>
        <td>{{ u.is_blacklisted ? 'Blacklisted' : u.is_active ? 'Active' : 'Deactivated' }}</td>
        <td><button class="btn btn-sm btn-outline-warning me-1" @click="setUser(u.id, { is_active: !u.is_active })">
              {{ u.is_active ? 'Deactivate' : 'Activate' }}</button>
            <button class="btn btn-sm btn-outline-danger" @click="setUser(u.id, { is_blacklisted: !u.is_blacklisted })">
              {{ u.is_blacklisted ? 'Unblacklist' : 'Blacklist' }}</button></td></tr></tbody></table>
  </div>

  <!-- BOOKINGS -->
  <div v-if="tab === 'Bookings'">
    <table class="table"><thead><tr><th>#</th><th>User</th><th>Trek</th><th>Date</th><th>Status</th></tr></thead>
      <tbody><tr v-for="b in bookings" :key="b.id"><td>{{ b.id }}</td><td>{{ b.user }}</td><td>{{ b.trek_name }}</td>
        <td>{{ (b.booking_date || '').slice(0, 10) }}</td><td>{{ b.status }}</td></tr></tbody></table>
  </div>

  <!-- Popular treks: simple bars (Chart.js is optional; add it via npm if you want charts) -->
  <div v-if="stats.popular?.length" class="mt-4">
    <h6>Popular treks</h6>
    <div v-for="p in stats.popular" :key="p.name" class="mb-1">
      {{ p.name }}
      <div class="progress"><div class="progress-bar bg-success" :style="{ width: (p.bookings / stats.popular[0].bookings) * 100 + '%' }">{{ p.bookings }}</div></div>
    </div>
  </div>
</template>

<script>
import { api } from "../api";
export default {
  data: () => ({
    stats: {}, treks: [], staff: [], users: [], bookings: [], q: "", err: "",
    tabs: ["Treks", "Staff", "Users", "Bookings"], tab: "Treks",
    cards: { total_treks: "Treks", total_users: "Users", total_staff: "Staff", total_bookings: "Bookings" },
    statuses: ["Pending", "Approved", "Open", "Closed", "Completed"],
    nt: { name: "", location: "", difficulty: "", duration_days: "", available_slots: "", start_date: "" },
    ns: { name: "", username: "", email: "", contact: "", password: "" },
  }),
  mounted() { this.loadAll(); },
  methods: {
    async loadAll() {
      const q = encodeURIComponent(this.q);
      [this.stats, this.treks, this.staff, this.users, this.bookings] = await Promise.all([
        api("/admin/dashboard"), api(`/admin/treks?q=${q}`), api(`/admin/staff?q=${q}`),
        api(`/admin/users?q=${q}`), api("/admin/bookings"),
      ]);
    },
    async run(fn) { try { this.err = ""; await fn(); await this.loadAll(); } catch (e) { this.err = e.message; } },
    createTrek() { return this.run(async () => {
      const body = { ...this.nt }; if (!body.start_date) delete body.start_date;
      await api("/admin/treks", { method: "POST", body });
      this.nt = { name: "", location: "", difficulty: "", duration_days: "", available_slots: "", start_date: "" }; }); },
    setTrek(t, body) { return this.run(() => api(`/admin/treks/${t.id}`, { method: "PUT", body })); },
    delTrek(t) { if (confirm(`Delete ${t.name}?`)) return this.run(() => api(`/admin/treks/${t.id}`, { method: "DELETE" })); },
    assign(t, staff_id) { if (staff_id) return this.run(() => api(`/admin/treks/${t.id}/assign`, { method: "POST", body: { staff_id: +staff_id } })); },
    addStaff() { return this.run(async () => {
      await api("/admin/staff", { method: "POST", body: this.ns });
      this.ns = { name: "", username: "", email: "", contact: "", password: "" }; }); },
    setUser(id, body) { return this.run(() => api(`/admin/users/${id}/status`, { method: "POST", body })); },
  },
};
</script>
