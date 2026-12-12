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
                        <RouterLink class="router-link" to="reports">Reports</RouterLink>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <b>Staffs</b>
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
                    <h2>Staff Profiles</h2>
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
                                <p>ACTIVE STAFFS</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>INACTIVE STAFFS</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>TOTAL STAFFS</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Users List</h3>
                                <select>
                                    <option value="" disabled selected>Filter</option>
                                    <option value="all">All</option>
                                    <option value="active">Active</option>
                                    <option value="inactive">Inactive</option>
                                </select>
                            </div>
                            <table>
                                <thead>
                                    <tr>
                                        <td>User id</td>
                                        <td>Name</td>
                                        <td>Contacts</td>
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
                        </div>
                    </div>
                </div>

                <div class="form-wrapper">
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
                        <div class="alert">
                            <div class="additional-symbol"><p>+</p></div>
                            <p>New user created</p>
                        </div>
                        <div class="alert">
                            <div class="update-symbol"><p>i</p></div>
                            <p>User details updated</p>
                        </div>
                        <div class="alert">
                            <div class="warning-symbol"><p>-</p></div>
                            <p>User removed</p>
                        </div>
                        <div class="alert">
                            <div class="attention-symbol"><p>!</p></div>
                            <p>Invalid operation</p>
                        </div>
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
                        <div class="alert">
                            <div class="additional-symbol"><p>+</p></div>
                            <p>Message sent to all staffs</p>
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