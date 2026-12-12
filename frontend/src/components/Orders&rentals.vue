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
                        <b>Orders & rentals</b>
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
                    <h2>Transactions Management</h2>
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
                                <p>COMPLETED</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>PENDING</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>DUE</p>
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
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Orders and Rentals List</h3>
                                <select class="rounded">
                                    <option value="" disabled selected>Filter</option>
                                    <option value="all">All</option>
                                    <option value="complete">Completed</option>
                                    <option value="cancelled">Cancelled</option>
                                    <option value="pending">Pending</option>
                                    <option value="due">Due</option>
                                </select>
                            </div>
                            <table>
                                <thead>
                                    <tr>
                                        <td>Order id</td>
                                        <td>Item id</td>
                                        <td>Type</td>
                                        <td>Status</td>
                                        <td>Actions</td>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td>data</td>
                                        <td>data</td>
                                        <td>data</td>
                                        <td>data</td>
                                        <td class="action-buttons">
                                            <div>
                                                <button class="rounded" id="update-button"><img :src="placeholderSvg" alt="actions"></button>
                                                <button class="rounded" id="delete-button"><img :src="placeholderSvg" alt="actions"></button>                                            
                                            </div>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                            <p>No orders or rentals found in transaction.</p>
                        </div>
                    </div>
                </div>

                <div class="form-wrapper">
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
                        <div class="alert">
                            <div class="additional-symbol"><p>+</p></div>
                            <p>Item added</p>
                        </div>
                        <div class="alert">
                            <div class="update-symbol"><p>i</p></div>
                            <p>Item updated</p>
                        </div>
                        <div class="alert">
                            <div class="warning-symbol"><p>-</p></div>
                            <p>Item removed</p>
                        </div>
                        <div class="alert">
                            <div class="attention-symbol"><p>!</p></div>
                            <p>Invalid operation</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>