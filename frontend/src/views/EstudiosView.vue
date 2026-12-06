<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { api, type Estudio } from '../services/api'

const estudios = ref<Estudio[]>([])
const error = ref('')

onMounted(async () => {
  try { estudios.value = await api.listarEstudios() }
  catch (e) { error.value = String(e) }
})
</script>

<template>
  <h2>Estudios</h2>
  <p v-if="error">{{ error }}</p>
  <ul>
    <li v-for="e in estudios" :key="e.id">
      <RouterLink :to="`/estudios/${e.id}`">{{ e.id }}</RouterLink> — {{ e.estado }}
    </li>
  </ul>
</template>
