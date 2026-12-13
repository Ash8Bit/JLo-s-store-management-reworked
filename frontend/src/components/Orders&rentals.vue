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
    const address = `${API_URL}/api/orders&rentals`
    const router = useRouter()
    const errorMessage = ref(null)

    const orderOption = ref('all')
    const username = ref('')
    const role = ref('')
    const notices = ref(0)
    const metrics = ref(null)
    const orders = ref(null)

    const payload = ref(null)

    async function filterOption() {
        payload.value = { option: orderOption.value }
        const { data, error } = await postRequest(address, toRaw(payload.value))

        if (data.value && !error.value) {
            orders.value = data.value.orders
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
            orders.value = data.value.orders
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
                        <b>Orders & rentals</b>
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
                    <h2>Transactions Management</h2>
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
                                <h4>{{ metrics?.completed }}</h4>
                                <p>COMPLETED</p>
                            </div>
                            <img :src="orderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.pending }}</h4>
                                <p>PENDING</p>
                            </div>
                            <img :src="orderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.due }}</h4>
                                <p>DUE</p>
                            </div>
                            <img :src="orderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.orders }}</h4>
                                <p>TOTAL ORDERS</p>
                            </div>
                            <img :src="orderSvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Orders and Rentals List</h3>
                                <select v-model="orderOption" v-on:change="filterOption()">
                                    <option value="" disabled selected>Filter</option>
                                    <option value="all">All</option>
                                    <option value="completed">Completed</option>
                                    <option value="cancelled">Cancelled</option>
                                    <option value="pending">Pending</option>
                                    <option value="due">Due</option>
                                </select>
                            </div>
                            <table v-if="orders">
                                <thead>
                                    <tr>
                                        <th>Order id</th>
                                        <th>Item id</th>
                                        <th>Type</th>
                                        <th>Status</th>
                                        <!-- <th>Actions</th> -->
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr v-for="order in orders">
                                        <td>{{ order.order_id }}</td>
                                        <td>{{ order.inventory_id }}</td>
                                        <td>{{ order.type }}</td>
                                        <td>{{ order.status }}</td>
                                        <!-- <td class="action-buttons">
                                            <div>
                                                <button class="rounded" id="update-button"><img :src="placeholderSvg" alt="actions"></button>
                                                <button class="rounded" id="delete-button"><img :src="placeholderSvg" alt="actions"></button>                                            
                                            </div>

                                            planned for the future 

                                        </td> -->
                                    </tr>
                                </tbody>
                            </table>
                            <p v-else>No orders found in transaction.</p>
                        </div>
                    </div>
                </div>

                <!-- <div class="form-wrapper"> 
                    <div class="form-container">
                        <h3>Add New Orders to Transaction</h3>
                        <form>
                            <label for="customerId">Customer ID:</label>
                            <input type="number" placeholder="Enter valid customer id (e.g., 1 - 1000)" required>
                            <label for="itemId">Item ID:</label>
                            <input type="number" placeholder="Enter valid item id (e.g., 1 - 1000)" required>
                            <label for="orderQuantity">Order Quantity:</label>
                            <input type="number" placeholder="1" required>
                            <div>
                                <button class="rounded" type="button">Add</button>
                                <button class="rounded" type="button">Cancel</button>
                            </div>
                            <button class="rounded" type="submit">Confirm</button>
                        </form>
                        <p>Orders to add: </p>
                    </div>
                </div> -->
            </div>
        </section>
    </main>
</template>