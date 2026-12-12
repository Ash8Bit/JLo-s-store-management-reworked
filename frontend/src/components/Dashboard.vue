<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { onMounted, ref } from 'vue'
    import { useRouter } from 'vue-router'
    import { toggleSection, getRequest } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/dashboard`
    const router = useRouter()

    const username = ref('')
    const role = ref('')

    onMounted(async () => {
        const { data, error, loading } = await getRequest(address)        
        if (data.value && !error.value) {
            username.value = data.value.userName
            role.value = data.value.userRole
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
                        <b>Dashboard</b>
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
                        <RouterLink class="router-link" to="customers">Customers</RouterLink>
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
                    <h2>Store Overview</h2>
                    <p>Signed in as: {{ username }} <span :class="role.toLocaleLowerCase()">{{ role }}</span></p>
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
                                <p>TOTAL STOCKS</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>TOTAL ORDERS</p>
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

                    <div class="sales-history-wrapper">
                        <div class="sales-history-container">
                            <h3>Sales History</h3>
                            <div class="column graph">
                                <div class="line-value-container">
                                    <p>1000000</p>
                                    <p>800000</p>
                                    <p>600000</p>
                                    <p>400000</p>
                                    <p>200000</p>
                                    <p>0</p>
                                </div>
                                <div class="frame">
                                    <div class="column-item">
                                        <div class="bar" style="height: 50%;"></div>
                                        <p>2022</p>
                                    </div>
                                    <div class="column-item">
                                        <div class="bar" style="height: 50%;"></div>
                                        <p>2023</p>
                                    </div>
                                    <div class="column-item">
                                        <div class="bar" style="height: 50%;"></div>
                                        <p>2024</p>
                                    </div>
                                    <div class="column-item">
                                        <div class="bar" style="height: 50%;"></div>
                                        <p>2025</p>
                                    </div>
                                    <div class="column-item">
                                        <div class="bar" style="height: 50%;"></div>
                                        <p>2026</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="notice-wrapper">
                    <div class="notice-container">
                        <h3>Recent Activities</h3>
                        <ul>
                            <li>
                                <div class="additional-symbol"><p>+</p></div>
                                <div>
                                    <h4>Something</h4>
                                    <p>data</p>
                                </div>
                            </li>
                            <li>
                                <div class="update-symbol"><p>i</p></div>
                                <div>
                                    <h4>Something</h4>
                                    <p>data</p>
                                </div>
                            </li>
                            <li>
                                <div class="warning-symbol"><p>-</p></div>
                                <div>
                                    <h4>Something</h4>
                                    <p>data</p>
                                </div>
                            </li>
                        </ul>
                        <p>No activities were made.</p>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>