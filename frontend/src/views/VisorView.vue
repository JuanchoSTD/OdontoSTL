<script setup lang="ts">
import VisorStl from '../components/VisorStl.vue'
import { api } from '../services/api'

const props = defineProps<{ id: string }>()
const urls = [1, 2, 3, 4, 5].map((n) => api.urlStl(props.id, n))
</script>

<template>
  <h2>Estudio {{ id }}</h2>
  <VisorStl :urls="urls" />
</template>
