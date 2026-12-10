import { createRouter, createWebHistory } from 'vue-router';
import { createApp } from 'vue'
import App from './App.vue';
import './style.css'

// Main pages
import Login from './components/Login.vue'
import Dashboard from './components/Dashboard.vue'

const routes = [
    { path: '/', name: 'login', component: Login },
    { path: '/store/dashboard', name: 'dashboard', component: Dashboard }
]

const router = createRouter({
    history: createWebHistory(), routes
})

// Additionals
export function toggleMenu() {
    const menu = document.querySelector('.aside-wrapper')
    menu.classList.toggle('is-toggled')
}
// Create and initialize app
const app = createApp(App)
app.use(router)
app.mount('#app')