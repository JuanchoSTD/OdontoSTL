<script setup lang="ts">
import { ref } from 'vue'
import { api } from '../services/api'

const mensaje = ref('')

async function subir(ev: Event) {
  const archivo = (ev.target as HTMLInputElement).files?.[0]
  if (!archivo) return
  try {
    const e = await api.subirEstudio(archivo)
    mensaje.value = `Estudio ${e.id} creado`
  } catch (err) { mensaje.value = String(err) }
}
</script>

<template>
  <h2>Subir estudio DICOM</h2>
  <input type="file" accept=".zip,.dcm" @change="subir" />
  <p>{{ mensaje }}</p>
</template>
