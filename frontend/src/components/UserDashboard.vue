<template>
  <ul class="nav nav-tabs mb-3">
    <li v-for="t in tabs" :key="t" class="nav-item">
      <a class="nav-link" :class="{ active: tab === t }" href="#" @click.prevent="tab = t">{{ t }}</a>
    </li>
  </ul>

  <TrekList v-if="tab === 'Available treks'" @booked="loadBookings" />

  <div v-if="tab === 'My bookings & history'">
    <div class="table-responsive">
      <table class="table align-middle">
        <thead><tr><th>Trek</th><th>Location</th><th>Trek status</th><th>Booking</th><th></th></tr></thead>
        <tbody>
          <tr v-for="b in bookings" :key="b.id">
            <td>{{ b.trek?.name }}</td><td>{{ b.trek?.location }}</td><td>{{ b.trek?.status }}</td>
            <td><span class="badge" :class="badge(b.status)">{{ b.status }}</span></td>
            <td><button v-if="b.status === 'Booked'" class="btn btn-sm btn-outline-danger" @click="cancel(b)">Cancel</button></td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="mt-3">
      <button class="btn btn-outline-success" :disabled="exporting" @click="exportCsv">
        {{ exporting ? "Exporting…" : "Export history (CSV)" }}</button>
      <span v-if="exportMsg" class="ms-2">{{ exportMsg }}</span>
    </div>
  </div>

  <form v-if="tab === 'Profile'" class="col-md-6" @submit.prevent="save">
    <div class="mb-3"><label class="form-label">Full name</label>
      <input v-model="me.full_name" class="form-control" required maxlength="120"></div>
    <div class="mb-3"><label class="form-label">Phone</label>
      <input v-model="me.phone" class="form-control" pattern="[0-9+ ]{7,15}" title="7-15 digits"></div>
    <button class="btn btn-success">Save</button>
    <span v-if="saved" class="ms-2 text-success">Saved ✓</span>
  </form>
</template>

<script>
import { api } from "../api";
import TrekList from "./TrekList.vue";
export default {
  components: { TrekList },
  data: () => ({ tabs: ["Available treks", "My bookings & history", "Profile"], tab: "Available treks",
                 bookings: [], me: {}, saved: false, exporting: false, exportMsg: "" }),
  async mounted() { this.loadBookings(); this.me = await api("/profile"); },
  methods: {
    async loadBookings() { this.bookings = await api("/bookings"); },
    badge: (s) => ({ Booked: "bg-primary", Completed: "bg-success", Cancelled: "bg-secondary" }[s]),
    async cancel(b) { await api(`/bookings/${b.id}/cancel`, { method: "POST" }); this.loadBookings(); },
    async exportCsv() {
      this.exporting = true; this.exportMsg = "";
      try {
        const { task_id } = await api("/export", { method: "POST" });
        const timer = setInterval(async () => {
          const r = await api(`/export/${task_id}`);
          if (r.state === "pending") return;
          clearInterval(timer); this.exporting = false;
          if (r.state === "done") {
            alert("Your booking history export is ready!");   // alert once the batch job finishes
            window.location.href = `/api/export/file/${r.file}`;
            this.exportMsg = "Downloaded ✓";
          } else { this.exportMsg = "Export failed, please retry."; }
        }, 1500);
      } catch (e) { this.exporting = false; this.exportMsg = e.message; }
    },
    async save() {
      this.me = await api("/profile", { method: "PUT", body: { full_name: this.me.full_name, phone: this.me.phone || "" } });
      this.saved = true; setTimeout(() => (this.saved = false), 2000);
    },
  },
};
</script>
