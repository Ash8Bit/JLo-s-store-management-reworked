<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import dashBoardSvg from '../assets/dashboard.svg'
    import inventorySvg from '../assets/inventory-alt.svg'
    import orderSvg from '../assets/order-history.svg'
    import customerSvg from '../assets/user-bag.svg'
    import reportSvg from '../assets/data-report.svg'
    import staffSvg from '../assets/users-alt.svg'
    import signoutSvg from '../assets/exit.svg'
    import alerts from '../assets/bell-ring.svg'
    import burger from '../assets/menu-burger.svg'
    
    import { onMounted, reactive, toRaw, ref } from 'vue'
    import { useRouter } from 'vue-router'
    import { toggleSection, getRequest, postRequest, putRequest, deleteRequest } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/customers`
    const router = useRouter()
    const errorMessage = ref(null)

    const customerOption = ref('all')
    const username = ref('')
    const role = ref('')
    const notices = ref(0)
    const metrics = ref(null)
    const customers = ref(null)

    const payload = ref(null)

    async function filterOption() {
        payload.value = { option: customerOption.value }
        const { data, error } = await postRequest(address, toRaw(payload.value))

        if (data.value && !error.value) {
            customers.value = data.value.customers
        } else {
            errorMessage.value = error.value
        }
    }

    onMounted(async () => {
        const { data, error } = await getRequest(address)        
        if (data.value && !error.value) {
            username.value = data.value.userName
            role.value = data.value.userRole
            metrics.value = data.value.metrics
            notices.value = data.value.notices
            customers.value = data.value.customers
        } else {
            errorMessage.value = error.value
        }
    })

    const handleLogout = async () => {
        await fetch(`${API_URL}/store/logout`, {
            method: 'POST',
            credentials: 'include'
        })
        router.push('/store/login')
    }
</script>

<template>
    <main>
        <aside class="menu-wrapper">
            <header>
                <h2>JLO'S BOUTIQUE</h2>
                <p>STORE MANAGEMENT</p>
            </header>
            <nav>
                <ul>
                    <li>
                        <img :src="dashBoardSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="dashboard">Dashboard</RouterLink>
                    </li>
                    <li>
                        <img :src="inventorySvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="inventory">Inventory</RouterLink>
                    </li>
                    <li>
                        <img :src="orderSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="orders&rentals">Orders & rentals</RouterLink>
                    </li>
                    <li>
                        <img :src="customerSvg" alt="dashboard icon">
                        <b>Customers</b>
                    </li>
                    <li>
                        <img :src="reportSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="reports">Reports</RouterLink>
                    </li>
                    <li v-if="role === 'ADMIN' || role === 'MANAGER'">
                        <img :src="staffSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="staffs">Staffs</RouterLink>
                    </li>
                    <li>
                        <img :src="signoutSvg" alt="dashboard icon">
                        <a class="router-link" @click.prevent="handleLogout" href="#">Sign out</a>                        
                    </li>
                </ul>
            </nav>
        </aside>
        <section class="page-wrapper">
            <header>
                <div>
                    <h2>Customers List</h2>
                    <p>Signed in as: {{ username }} <span :class="role.toLocaleLowerCase()">{{ role }}</span></p>
                </div>
                <div class="header-settings">
                    <img :src="alerts" alt="notifications">
                    <div class="notification-count">
                        <p v-if="notices < 100">{{ notices }}</p>
                        <p v-else>99+</p>
                    </div>
                    <button id="drop-down-button" v-on:click="toggleSection('menu')">
                        <img :src="burger" alt="drop-down">
                    </button>
                </div>
            </header>
            
            <div class="page-container">
                <div class="inner-container">
                    <div class="metric-wrapper">
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.active }}</h4>
                                <p>ACTIVE</p>
                            </div>
                            <img :src="customerSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.inactive }}</h4>
                                <p>INACTIVE</p>
                            </div>
                            <img :src="customerSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.customers }}</h4>
                                <p>CUSTOMERS</p>
                            </div>
                            <img :src="customerSvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Customers Information</h3>
                                <select v-model="customerOption" v-on:change="filterOption()">
                                    <option value="" disabled selected>Filter</option>
                                    <option value="all">All</option>
                                    <option value="active">Active</option>
                                    <option value="inactive">Inactive</option>
                                    <option value="due">Due</option>
                                </select>
                            </div>
                            <table v-if="customers">
                                <thead>
                                    <tr>
                                        <th>Customer id</th>
                                        <th>Name</th>
                                        <th>Contacts</th>
                                        <th>Total amount spent</th>
                                        <th>Status</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr v-for="customer in customers">
                                        <td>{{ customer.id }}</td>
                                        <td>{{ customer.name }}</td>
                                        <td>{{ customer.contacts }}</td>
                                        <td>{{ customer.total_spent }}</td>
                                        <td>{{ customer.status }}</td>
                                    </tr>
                                </tbody>
                            </table>
                            <p v-else>No customers found.</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>