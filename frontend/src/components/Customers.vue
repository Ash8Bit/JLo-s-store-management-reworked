<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { onMounted, ref } from 'vue'
    import { useRouter } from 'vue-router'
    import { toggleSection, getRequest } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/inventory`
    const router = useRouter()
    const errorMessage = ref(null)

    const username = ref('')
    const role = ref('')
    const notices = ref(0)

    onMounted(async () => {
        const { data, error } = await getRequest(address)        
        if (data.value && !error.value) {
            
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
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="dashboard">Dashboard</RouterLink>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="inventory">Inventory</RouterLink>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="orders&rentals">Orders & rentals</RouterLink>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <b>Customers</b>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="reports">Reports</RouterLink>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="staffs">Staffs</RouterLink>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <a class="router-link" @click.prevent="handleLogout" href="#">Sign out</a>                        
                    </li>
                </ul>
            </nav>
        </aside>
        <section class="page-wrapper">
            <header>
                <div>
                    <h2>Customers List</h2>
                    <p>Signed in as: user <span class="admin">admin</span></p>
                </div>
                <div class="header-settings">
                    <img :src="placeholderSvg" alt="notifications">
                    <div class="notification-count">
                        <p>99+</p>
                    </div>
                    <button id="drop-down-button" v-on:click="toggleSection('menu')">
                        <img :src="placeholderSvg" alt="drop-down">
                    </button>
                </div>
            </header>
            
            <div class="page-container">
                <div class="inner-container">
                    <div class="metric-wrapper">
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>ACTIVE</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>INACTIVE</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>CUSTOMERS</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Customers Information</h3>
                                <select class="rounded">
                                    <option value="" disabled selected>Filter</option>
                                    <option value="active">Active</option>
                                    <option value="inactve">Inactive</option>
                                    <option value="due">Due</option>
                                </select>
                            </div>
                            <table>
                                <thead>
                                    <tr>
                                        <td>Customer id</td>
                                        <td>Name</td>
                                        <td>Contacts</td>
                                        <td>Total amount spent</td>
                                        <td>Status</td>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td>data</td>
                                        <td>data</td>
                                        <td>data</td>
                                        <td>data</td>
                                        <td>data</td>
                                    </tr>
                                </tbody>
                            </table>
                            <p>No customers found in list.</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>