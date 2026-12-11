import { createRouter, createWebHistory } from 'vue-router';
import { createApp } from 'vue'
import App from './App.vue';
import './style.css'

// Main pages
import Login from './components/Login.vue'
import Forgot from './components/Forgot.vue'
import Dashboard from './components/Dashboard.vue'
import Inventory from './components/Inventory.vue'
import OrdersRentals from './components/Orders&rentals.vue'
import Customers from './components/Customers.vue'
import Reports from './components/Reports.vue'
import Staffs from './components/Staffs.vue'

const routes = [
    { path: '/store/login', name: 'login', component: Login },
    { path: '/store/forgot', name: 'forgot', component: Forgot },
    { path: '/store/dashboard', name: 'dashboard', component: Dashboard },
    { path: '/store/inventory', name: 'inventory', component: Inventory },
    { path: '/store/orders&rentals', name: 'orders&rentals', component: OrdersRentals },
    { path: '/store/customers', name: 'customers', component: Customers },
    { path: '/store/reports', name: 'reports', component: Reports },
    { path: '/store/staffs', name: 'staff', component: Staffs }
]

const router = createRouter({
    history: createWebHistory(), routes
})

// Additionals
export function toggleMenu() {
    const menu = document.querySelector('.menu-wrapper')
    menu.classList.toggle('toggled')
}

// Create and initialize app
const app = createApp(App)
app.use(router)
app.mount('#app')