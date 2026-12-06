<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'
import * as THREE from 'three'
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js'
import { STLLoader } from 'three/examples/jsm/loaders/STLLoader.js'

const props = defineProps<{ urls: string[] }>()
const contenedor = ref<HTMLDivElement>()

let renderer: THREE.WebGLRenderer
let frame = 0

onMounted(() => {
  const el = contenedor.value!
  const escena = new THREE.Scene()
  escena.background = new THREE.Color(0x1e1e1e)
  const camara = new THREE.PerspectiveCamera(45, el.clientWidth / el.clientHeight, 0.1, 5000)
  camara.position.set(0, 0, 200)

  renderer = new THREE.WebGLRenderer({ antialias: true })
  renderer.setSize(el.clientWidth, el.clientHeight)
  el.appendChild(renderer.domElement)

  escena.add(new THREE.AmbientLight(0xffffff, 0.6))
  const luz = new THREE.DirectionalLight(0xffffff, 1.5)
  luz.position.set(1, 1, 1)
  escena.add(luz)

  const controles = new OrbitControls(camara, renderer.domElement)
  const loader = new STLLoader()
  props.urls.forEach((url) => {
    loader.load(url, (geo) => {
      escena.add(new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xe8e0d0 })))
    })
  })

  const animar = () => {
    frame = requestAnimationFrame(animar)
    controles.update()
    renderer.render(escena, camara)
  }
  animar()
})

onBeforeUnmount(() => {
  cancelAnimationFrame(frame)
  renderer?.dispose()
})
</script>

<template>
  <div ref="contenedor" class="visor"></div>
</template>

<style scoped>
.visor { width: 100%; height: 70vh; }
</style>
