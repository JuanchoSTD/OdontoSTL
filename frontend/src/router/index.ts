import { createRouter, createWebHistory } from 'vue-router'
import EstudiosView from '../views/EstudiosView.vue'
import SubirView from '../views/SubirView.vue'
import VisorView from '../views/VisorView.vue'

export default createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: EstudiosView },
    { path: '/subir', component: SubirView },
    { path: '/estudios/:id', component: VisorView, props: true },
  ],
})
