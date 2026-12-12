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
                        <RouterLink class="router-link" to="customers">Customers</RouterLink>
                    </li>
                    
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <b>Reports</b>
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
                    <h2>Business Reports</h2>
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
                                <h4>₱value</h4>
                                <p>SALES REVENUE</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>₱value</h4>
                                <p>RECIEVABLES</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>₱value</h4>
                                <p>STOCKS VALUE</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                    </div>

                    <div class="sales-history-wrapper">
                        <div class="sales-history-container">
                            <h3>Revenue Distribution</h3>
                            <div class="graph">
                                <div class="line-container">
                                    <h4>By Item Category:</h4>
                                    <div class="line-item">
                                            <p>Dress</p>
                                            <div class="bar" style="width: 50%;"></div>
                                            <p>50%</p>
                                    </div>
                                    <div class="line-item">
                                            <p>Accessories</p>
                                            <div class="bar" style="width: 50%;"></div>
                                            <p>50%</p>
                                    </div>
                                    <div class="line-item">
                                            <p>Others</p>
                                            <div class="bar" style="width: 50%;"></div>
                                            <p>50%</p>
                                    </div>
                                    <h4>By Type:</h4>
                                    <div class="line-item">
                                            <p>Retails</p>
                                            <div class="bar" style="width: 50%;"></div>
                                            <p>50%</p>
                                    </div>
                                    <div class="line-item">
                                            <p>Rentals</p>
                                            <div class="bar" style="width: 50%;"></div>
                                            <p>50%</p>
                                    </div>
                                    <div class="line-item">
                                            <p>Both</p>
                                            <div class="bar" style="width: 50%;"></div>
                                            <p>50%</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="notice-wrapper">
                    <div class="notice-container">
                        <h3>Attention Needed!</h3>
                        <ul>
                            <li>
                                <div class="attention-symbol"><p>!</p></div>
                                <div>
                                    <h4>Something</h4>
                                    <p>data</p>
                                </div>
                            </li>
                            <li>
                                <div class="attention-symbol"><p>!</p></div>
                                <div>
                                    <h4>Something</h4>
                                    <p>data</p>
                                </div>
                            </li>
                        </ul>
                        <p>No work needed.</p>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>