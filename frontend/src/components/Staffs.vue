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
    const address = `${API_URL}/api/staffs`
    const router = useRouter()
    const errorMessage = ref(null)

    const staffOption = ref('all')
    const username = ref('')
    const role = ref('')
    const notices = ref(0)
    const metrics = ref(null)
    const staffs = ref(null)

    const payload = ref(null)

    async function filterOption() {
        payload.value = { option: staffOption.value }
        const { data, error } = await postRequest(address, toRaw(payload.value))

        if (data.value && !error.value) {
            staffs.value = data.value.staffs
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
            staffs.value = data.value.staffs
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
                        <RouterLink class="router-link" to="customers">Customers</RouterLink>
                    </li>
                    <li>
                        <img :src="reportSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="reports">Reports</RouterLink>
                    </li>
                    <li>
                        <img :src="staffSvg" alt="dashboard icon">
                        <b>Staffs</b>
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
                    <h2>Staff Profiles</h2>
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
                                <p>ACTIVE STAFFS</p>
                            </div>
                            <img :src="staffSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.inactive }}</h4>
                                <p>INACTIVE STAFFS</p>
                            </div>
                            <img :src="staffSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.staffs }}</h4>
                                <p>TOTAL STAFFS</p>
                            </div>
                            <img :src="staffSvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Users List</h3>
                                <select v-model="staffOption" v-on:change="filterOption()">
                                    <option value="" disabled selected>Filter</option>
                                    <option value="all">All</option>
                                    <option value="active">Active</option>
                                    <option value="inactive">Inactive</option>
                                </select>
                            </div>
                            <table v-if="staffs">
                                <thead>
                                    <tr>
                                        <th>User id</th>
                                        <th>Name</th>
                                        <th>Contacts</th>
                                        <th>Status</th>
                                        <!-- <th>Actions</th> -->
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr v-for="staff in staffs">
                                        <td>{{ staff.id }}</td>
                                        <td>{{ staff.name }}</td>
                                        <td>{{ staff.contacts }}</td>
                                        <td>{{ staff.status }}</td>
                                        <!-- <td class="action-buttons">
                                            <div>
                                                <button class="rounded" id="update-button"><img :src="placeholderSvg" alt="actions"></button>
                                                <button class="rounded" id="delete-button"><img :src="placeholderSvg" alt="actions"></button>                                            
                                            </div>
                                        </td> -->
                                    </tr>
                                </tbody>
                            </table>
                            <p v-else>No staffs found.</p>
                        </div>
                    </div>
                </div>

                <!-- <div class="form-wrapper">
                    <div class="form-container">
                        <h3>Add New Users to Management</h3>
                        <form>
                            <label for="staffName">Staff Name:</label>
                            <input type="text" placeholder="(e.g., Juan Dela Cruz)" required>
                            <label for="contacts">Contacts:</label>
                            <input type="text" placeholder="email or phone number" required>
                            <label for="userName">User Name</label>
                            <input type="text" placeholder="Username mustn't be 25 characters long!" required>
                            <label for="password">Password</label>
                            <input type="text" placeholder="Password length of 8 is ideal" required>
                            <select required>
                                <option value="" disabled selected>User role</option>
                                <option value="STAFF">Staff</option>
                                <option value="MANAGER">Manager</option>
                                <option value="ADMIN">Admin</option>
                            </select>
                            <div>
                                
                            </div>
                            <div>
                                <button class="rounded" type="button">Add</button>
                                <button class="rounded" type="button">Cancel</button>
                            </div>
                            <button class="rounded" type="submit">Confirm</button>
                        </form>
                    </div>
                </div>
                <div class="form-wrapper">
                    <div class="form-container">
                        <h3>Compose a Message to Staffs</h3>
                        <form>
                            <label for="staffName">Title:</label>
                            <input type="text" placeholder="(e.g., Attention to all staffs)" required>
                            <label for="contacts">Message:</label>
                            <textarea required></textarea>
                            <div>
                                <button class="rounded" type="submit">Send</button>
                                <button class="rounded" type="button">Cancel</button>
                            </div>
                        </form>
                    </div>
                </div> -->
            </div>
        </section>
    </main>
</template>