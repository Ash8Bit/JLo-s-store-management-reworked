<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { useRouter } from 'vue-router'
    import { toggleSection } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/login`
    const router = useRouter()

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
                        <b>Inventory</b>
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
                    <h2>Inventory Management</h2>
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
                                <p>IN STOCK</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>OUT STOCK</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>LOW STOCK</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>TOTAL STOCK</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Inventory Stocks</h3>
                                <select>
                                    <option value="" disabled selected>Filter</option>
                                    <option value="all">All</option>
                                    <option value="instock">In stock</option>
                                    <option value="outstock">Out stock</option>
                                    <option value="lowstock">Low stock</option>
                                </select>
                            </div>
                            <table>
                                <thead>
                                    <tr>
                                        <td>Item id</td>
                                        <td>Item name</td>
                                        <td>Available</td>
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
                            <p>No item in found in stock.</p>
                        </div>
                    </div>
                </div>

                <div class="form-wrapper">
                    <div class="form-container">
                        <h3>Add New Item to Inventory</h3>
                        <form>
                            <label for="itemName">Item Name</label>
                            <input type="text" placeholder="(e.g., Blouse, etc.)" required>
                            <div>
                                <select class="rounded" required>
                                    <option value="" disabled selected>Category</option>
                                    <option value="DRESS">Dress</option>
                                    <option value="ACCESSORY">Accessories</option>
                                    <option value="OTHERS">Others</option>
                                </select>
                                <select class="rounded" required>
                                    <option value="" disabled selected>Item type</option>
                                    <option value="RETAIL">Retail</option>
                                    <option value="RENTAL">Rental</option>
                                    <option value="BOTH">Both</option>
                                </select>
                            </div>
                            <label for="unitPrice">Unit Price:</label>
                            <input type="number" placeholder="₱0.00" required>
                            <label for="rentalPrice">Rental Price:</label>
                            <input type="number" placeholder="₱0.00" required>
                            <label for="inHand">Item in hand:</label>
                            <input type="number" placeholder="0" required>
                            <div>
                                <button class="rounded" type="button">Add</button>
                                <button class="rounded" type="button">Cancel</button>
                            </div>
                            <button class="rounded" type="submit">Confirm</button>
                        </form>
                        <p>Items to add:</p>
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