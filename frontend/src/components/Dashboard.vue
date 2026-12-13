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

    import { onMounted, ref } from 'vue'
    import { useRouter } from 'vue-router'
    import { toggleSection, getRequest } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/dashboard`
    const router = useRouter()
    const errorMessage = ref(null)

    const username = ref('')
    const role = ref('')
    const notices = ref(0)
    const metrics = ref(null)
    const sales = ref(null)
    const activities = ref(null)

    onMounted(async () => {
        const { data, error } = await getRequest(address)        
        if (data.value && !error.value) {
            username.value = data.value.userName
            role.value = data.value.userRole
            metrics.value = data.value.metrics
            notices.value = data.value.notices
            sales.value = data.value.sales
            activities.value = data.value.activities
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
                        <b>Dashboard</b>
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
                    <h2>Store Overview</h2>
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
                                <h4>{{ metrics?.stocks }}</h4>
                                <p>TOTAL STOCKS</p>
                            </div>
                            <img :src="inventorySvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.orders }}</h4>
                                <p>TOTAL ORDERS</p>
                            </div>
                            <img :src="orderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.customers }}</h4>
                                <p>CUSTOMERS</p>
                            </div>
                            <img :src="customerSvg" alt="metric">
                        </div>
                    </div>

                    <div class="sales-history-wrapper">
                        <div class="sales-history-container">
                            <h3>Sales History</h3>
                            <div class="column graph" v-if="sales">
                                <div class="line-value-container">
                                    <p>1000000</p>
                                    <p>800000</p>
                                    <p>600000</p>
                                    <p>400000</p>
                                    <p>200000</p>
                                    <p>0</p>
                                </div>
                                <div class="frame">
                                    <div class="column-item" v-for="sale in sales">
                                        <div class="bar" :style="{ height: `${sale?.total}%` }"></div>
                                        <p>{{ sale?.sale_year }}</p>
                                    </div>
                                </div>
                            </div>
                            <p v-else>No sales found in history.</p>
                        </div>
                    </div>
                </div>

                <div class="notice-wrapper">
                    <div class="notice-container">
                        <h3>Recent Activities</h3>
                        <ul v-if="activities">
                            <li v-for="activity in activities">
                                <div>
                                    <h4>{{ activity.type }}</h4>
                                    <p>{{ activity.message }}</p>
                                </div>
                            </li>
                        </ul>
                        <p v-else>No activities were made.</p>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>