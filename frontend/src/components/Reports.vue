<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import dashBoardSvg from '../assets/dashboard.svg'
    import inventorySvg from '../assets/inventory-alt.svg'
    import orderSvg from '../assets/order-history.svg'
    import customerSvg from '../assets/user-bag.svg'
    import reportSvg from '../assets/data-report.svg'
    import staffSvg from '../assets/users-alt.svg'
    import signoutSvg from '../assets/exit.svg'
    import alert from '../assets/bell-ring.svg'
    import burger from '../assets/menu-burger.svg'

    import { onMounted, reactive, toRaw, ref } from 'vue'
    import { useRouter } from 'vue-router'
    import { toggleSection, getRequest, postRequest, putRequest, deleteRequest } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/reports`
    const router = useRouter()
    const errorMessage = ref(null)

    const username = ref('')
    const role = ref('')
    const notices = ref(0)
    const metrics = ref(null)
    const revenueByCategory = ref(null)
    const revenueByType = ref(null)
    const alerts = ref(null)

    onMounted(async () => {
        const { data, error } = await getRequest(address)        
        if (data.value && !error.value) {
            username.value = data.value.userName
            role.value = data.value.userRole
            metrics.value = data.value.metrics
            revenueByCategory.value = data.value.category
            revenueByType.value = data.value.type
            notices.value = data.value.notices
            alerts.value = data.value.alerts
        } else {
            errorMessage.value = error.value
        }
        console.log(alerts)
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
                        <RouterLink class="router-link" to="customers">Customers</RouterLink>
                    </li>
                    
                    <li>
                        <img :src="reportSvg" alt="dashboard icon">
                        <b>Reports</b>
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
                    <h2>Business Reports</h2>
                    <p>Signed in as: {{ username }} <span :class="role.toLocaleLowerCase()">{{ role }}</span></p>
                </div>
                <div class="header-settings">
                    <img :src="alert" alt="notifications">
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
                                <h4>₱{{ metrics?.revenue }}</h4>
                                <p>SALES REVENUE</p>
                            </div>
                            <img :src="reportSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>₱{{ metrics?.recievables }}</h4>
                                <p>RECIEVABLES</p>
                            </div>
                            <img :src="reportSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>₱{{ metrics?.stocks }}</h4>
                                <p>STOCKS VALUE</p>
                            </div>
                            <img :src="reportSvg" alt="metric">
                        </div>
                    </div>

                    <div class="sales-history-wrapper">
                        <div class="sales-history-container">
                            <h3>Revenue Distribution</h3>
                            <div class="graph">
                                <div class="line-container" v-if="revenueByCategory && revenueByType">
                                    <h4>By Item Category:</h4>
                                    <div class="line-item" v-for="revenue in revenueByCategory">
                                            <p>{{ revenue.category }}</p>
                                            <div class="bar" :style="{ width: `${revenue.result}%` }"></div>
                                            <p>{{ revenue.result }}%</p>
                                    </div>
                                    <h4>By Type:</h4>
                                    <div class="line-item" v-for="revenue in revenueByType">
                                            <p>{{ revenue.type }}</p>
                                            <div class="bar" :style="{ width: `${revenue.result}%` }"></div>
                                            <p>{{ revenue.result }}%</p>
                                    </div>
                                </div>
                                <p v-else>No distribution found.</p>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="notice-wrapper">
                    <div class="notice-container">
                        <h3>Attention Needed!</h3>
                        <ul v-if="alerts">
                            <li v-for="alert in alerts">
                                <div>
                                    <h4>{{ alert.title }}</h4>
                                    <p>{{ alert.message }}</p>
                                </div>
                            </li>
                        </ul>
                        <p v-else>No work needed.</p>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>