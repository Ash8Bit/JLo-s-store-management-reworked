import { createRouter, createWebHistory, useRouter } from 'vue-router';
import { createApp, ref } from 'vue'
import App from './App.vue';
import './style.css'

// Main pages
import Login from './components/Login.vue'
import Dashboard from './components/Dashboard.vue'
import Inventory from './components/Inventory.vue'
import OrdersRentals from './components/Orders&rentals.vue'
import Customers from './components/Customers.vue'
import Reports from './components/Reports.vue'
import Staffs from './components/Staffs.vue'

const routes = [
    { path: '/store/login', name: 'login', component: Login },
    { path: '/store/dashboard', name: 'dashboard', component: Dashboard, meta: { requiresAuth: true }},
    { path: '/store/inventory', name: 'inventory', component: Inventory, meta: { requiresAuth: true }},
    { path: '/store/orders&rentals', name: 'orders&rentals', component: OrdersRentals, meta: { requiresAuth: true }},
    { path: '/store/customers', name: 'customers', component: Customers, meta: { requiresAuth: true }},
    { path: '/store/reports', name: 'reports', component: Reports, meta: { requiresAuth: true }},
    { path: '/store/staffs', name: 'staff', component: Staffs, meta: { requiresAuth: true }},
    { path: '/:pathMatch(.*)*', redirect: '/store/login' }
]

const router = createRouter({ history: createWebHistory(), routes })
const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'

router.beforeEach(async (to) => {
    if (!to.meta.requiresAuth) {
        return true
    }

    try {
        const res = await fetch(`${API_URL}/store/me`, {
            method: 'GET',
            credentials: 'include'
        })

        // Not logged in - block navigation and redirect to login
        if (!res.ok) {
            return { name: 'login' }
        }

        // Logged in - allow navigation
        return true
    } catch (err) {
        // Backend unreachable - block access
        return { name: 'login' }
    }
})


export function toggleSection(section) {
    const loginSection = document.querySelector('.login-wrapper')
    const forgotSection = document.querySelector('.forgot-password-wrapper')
    const promptSection = document.querySelector('.message-wrapper')
    const menu = document.querySelector('.menu-wrapper')

    // 1. Reset all sections first so classes never clash when on login section
    if (loginSection) {
        loginSection.classList.remove('un-toggle')
        loginSection.classList.add('toggle')

        forgotSection.classList.remove('un-toggle')
        forgotSection.classList.add('toggle')

        promptSection.classList.remove('un-toggle')
        promptSection.classList.add('toggle')
    }

    // 2. Show only the requested section
    switch (section) {
        case 'menu':       
            menu.style.position = 'fixed'
            menu.classList.toggle('un-toggle')
            break
        case 'loginSection': 
            forgotSection.classList.remove('toggle')
            forgotSection.classList.add('un-toggle')
            break
        case 'forgotSection':
            loginSection.classList.remove('toggle')
            loginSection.classList.add('un-toggle')
            break
        case 'promptSection':
            promptSection.classList.remove('toggle')
            promptSection.classList.add('un-toggle')
            break
        default:
            console.log('Section not found!')
    }
}

export const getRequest = async (address) => {
    const data = ref(null)
    const error = ref(null)
    const loading = ref(true)

    try {
        const response = await fetch(
            address, 
            { 
                method: 'GET', 
                credentials: 'include'
            })
        const result = await response.json().catch(() => null)
        
        if (!response.ok) {
            throw new Error(result?.error || result?.msg || `HTTP error: ${response.status}`)
        }
        data.value = result
    } catch (err) {
        error.value = err.message
    } finally {
        loading.value = false;
    }

    return { data, error, loading }
}

export const postRequest = async (address, payload) => {
    const data = ref(null)
    const error = ref(null)
    const loading = ref(true)

    try {
        const response = await fetch(
            address, 
            { 
                method: 'POST', 
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload),
                credentials: 'include'
            })
        const result = await response.json().catch(() => null)
        
        if (!response.ok) {
            throw new Error(result?.error || result?.msg || `HTTP error: ${response.status}`)
        }
        data.value = result
    } catch (err) {
        error.value = err.message
    } finally {
        loading.value = false;
    }
    return { data, error, loading }
}

export const putRequest = async (address, payload) => {
    const data = ref(null)
    const error = ref(null)
    const loading = ref(true)

    try {
        const response = await fetch(
            address, 
            { 
                method: 'PUT', 
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload),
                credentials: 'include'
            })
        const result = await response.json().catch(() => null)
        
        if (!response.ok) {
            throw new Error(result?.error || result?.msg || `HTTP error: ${response.status}`)
        }
        data.value = result
    } catch (err) {
        error.value = err.message
    } finally {
        loading.value = false;
    }
    return { data, error, loading }
}

export const deleteRequest = async (address, payload) => {
    const data = ref(null)
    const error = ref(null)
    const loading = ref(true)

    try {
        const response = await fetch(
            address, 
            { 
                method: 'DELETE', 
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload),
                credentials: 'include'
            })
        const result = await response.json().catch(() => null)
        
        if (!response.ok) {
            throw new Error(result?.error || result?.msg || `HTTP error: ${response.status}`)
        }
        data.value = result
    } catch (err) {
        error.value = err.message
    } finally {
        loading.value = false;
    }
    return { data, error, loading }
}

// Create and initialize app
const app = createApp(App)
app.use(router)
app.mount('#app')