<template>
  <form class="row g-2 mb-3" @submit.prevent="load">
    <div class="col-12 col-md-3"><input v-model="f.q" class="form-control" placeholder="Search name"></div>
    <div class="col-6 col-md-3"><input v-model="f.location" class="form-control" placeholder="Location"></div>
    <div class="col-6 col-md-2">
      <select v-model="f.difficulty" class="form-select">
        <option value="">Any difficulty</option><option>Easy</option><option>Moderate</option><option>Hard</option>
      </select>
    </div>
    <div class="col-6 col-md-2"><input v-model="f.duration" type="number" min="1" class="form-control" placeholder="Max days"></div>
    <div class="col-6 col-md-2"><button class="btn btn-success w-100">Filter</button></div>
  </form>

  <div v-if="msg" class="alert" :class="isErr ? 'alert-danger' : 'alert-success'">{{ msg }}</div>

  <div class="row g-3">
    <div v-for="t in treks" :key="t.id" class="col-12 col-md-6 col-lg-4">
      <div class="card h-100 shadow-sm">
        <div class="card-body">
          <h5 class="card-title">{{ t.name }}</h5>
          <p class="mb-1 text-muted">📍 {{ t.location }} · {{ t.duration_days }} day(s)</p>
          <span class="badge bg-secondary me-1">{{ t.difficulty }}</span>
          <span class="badge" :class="t.status === 'Open' ? 'bg-success' : 'bg-warning text-dark'">{{ t.status }}</span>
          <p class="mt-2 mb-0">Slots left: <strong>{{ t.available_slots }}</strong></p>
        </div>
        <div class="card-footer bg-white">
          <button class="btn btn-sm btn-primary" :disabled="t.status !== 'Open' || t.available_slots < 1"
                  @click="book(t)">Book</button>
        </div>
      </div>
    </div>
    <p v-if="!treks.length" class="text-muted">No treks match your filters.</p>
  </div>
</template>

<script>
import { api } from "../api";
export default {
  emits: ["booked"],
  data: () => ({ treks: [], f: { q: "", location: "", difficulty: "", duration: "" }, msg: "", isErr: false }),
  mounted() { this.load(); },
  methods: {
    async load() {
      const qs = new URLSearchParams(Object.fromEntries(Object.entries(this.f).filter(([, v]) => v))).toString();
      this.treks = await api(`/treks?${qs}`);
    },
    async book(t) {
      try {
        await api("/bookings", { method: "POST", body: { trek_id: t.id } });
        this.msg = `Booked "${t.name}"!`; this.isErr = false;
        this.$emit("booked"); this.load();
      } catch (e) { this.msg = e.message; this.isErr = true; }
    },
  },
};
</script>
