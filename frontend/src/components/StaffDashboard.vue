<template>
  <h4>My assigned treks</h4>
  <div v-if="err" class="alert alert-danger">{{ err }}</div>
  <div class="table-responsive">
    <table class="table align-middle">
      <thead><tr><th>Trek</th><th>Status</th><th>Registered</th><th style="width:140px">Slots</th><th></th></tr></thead>
      <tbody>
        <tr v-for="t in treks" :key="t.id">
          <td>{{ t.name }}</td>
          <td>{{ t.status }}</td>
          <td>{{ t.registered }}</td>
          <td><input v-model.number="t.available_slots" type="number" min="0" class="form-control form-control-sm"></td>
          <td class="text-nowrap">
            <button class="btn btn-sm btn-outline-primary me-1" @click="saveSlots(t)">Save slots</button>
            <button class="btn btn-sm btn-outline-success me-1" :disabled="locked(t)" @click="setStatus(t,'Open')">Open</button>
            <button class="btn btn-sm btn-outline-warning me-1" :disabled="locked(t)" @click="setStatus(t,'Closed')">Close</button>
            <button class="btn btn-sm btn-outline-secondary me-1" @click="showParticipants(t)">Participants</button>
            <button class="btn btn-sm btn-success" :disabled="t.status==='Completed'" @click="complete(t)">Mark completed</button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>

  <div v-if="selected" class="card mt-3">
    <div class="card-header">Participants – {{ selected.name }}</div>
    <ul class="list-group list-group-flush">
      <li v-for="p in participants" :key="p.booking_id" class="list-group-item">
        {{ p.name }} · {{ p.email }} · {{ p.phone || "—" }} <span class="badge bg-info text-dark">{{ p.status }}</span>
      </li>
      <li v-if="!participants.length" class="list-group-item text-muted">No registrations yet.</li>
    </ul>
  </div>
</template>

<script>
import { api } from "../api";
export default {
  data: () => ({ treks: [], participants: [], selected: null, err: "" }),
  mounted() { this.load(); },
  methods: {
    locked: (t) => ["Pending", "Completed"].includes(t.status),
    async run(fn) { try { this.err = ""; await fn(); await this.load(); } catch (e) { this.err = e.message; } },
    async load() { this.treks = await api("/staff/treks"); },
    saveSlots(t) { return this.run(() => api(`/staff/treks/${t.id}`, { method: "PUT", body: { available_slots: t.available_slots } })); },
    setStatus(t, status) { return this.run(() => api(`/staff/treks/${t.id}`, { method: "PUT", body: { status } })); },
    complete(t) { return this.run(() => api(`/staff/treks/${t.id}/complete`, { method: "POST" })); },
    async showParticipants(t) { this.selected = t; this.participants = await api(`/staff/treks/${t.id}/participants`); },
  },
};
</script>
