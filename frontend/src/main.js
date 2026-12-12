import { createRouter, createWebHistory } from 'vue-router';
import { createApp } from 'vue'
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

// Additional components for web interactive pages
// export function toggleSection(section) {
//     console.log('Toggled')
//     switch (section) {
//         case 'loginSection':
//             loginIsVisible.value = false
//             forgotIsVisible.value = true
//             break
//         case 'forgotSection':
//             promptIsVisible.value = false
//             forgotIsVisible.value = false
//             loginIsVisible.value = true
//             break
//         case 'promptSection':
//             forgotIsVisible.value = false
//             promptIsVisible.value = true
//             break
//         default:
//             console.log('Section not found!')
//     }
// }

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


// Create and initialize app
const app = createApp(App)
app.use(router)
app.mount('#app')