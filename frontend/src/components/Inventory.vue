<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { toggleMenu } from '../main';
</script>

<template>
    <main>
        <aside class="menu-wrapper">
            <header>
                <h2>JLO'S BOUTIQUE</h2>
                <P>STORE MANAGEMENT</P>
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
                        <a class="router-link" href="#">Sign out</a>                        
                    </li>
                </ul>
            </nav>
        </aside>
        <section class="page-wrapper">
            <header>
                <div>
                    <h2>Inventory Management</h2>
                    <p>Signed in as: </p>
                </div>
                <div class="header-settings">
                    <img :src="placeholderSvg" alt="notifications">
                    <div class="notification-count">
                        <p>99+</p>
                    </div>
                    <button id="drop-down-button" v-on:click="toggleMenu">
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
                        <p>Items to add: </p>
                        <form>
                            <input type="text" placeholder="Item name" required>
                            <div>
                                <select class="rounded" required>
                                    <option value="" disabled selected>Category</option>
                                    <option value="DRESS">Dress</option>
                                    <option value="ACCESSORIES">Accessories</option>
                                    <option value="OTHERS">Others</option>
                                </select>
                                <select class="rounded" required>
                                    <option value="" disabled selected>Item type</option>
                                    <option value="RETAIL">Retail</option>
                                    <option value="RENTAL">Rental</option>
                                </select>
                            </div>
                            <input type="number" placeholder="Unit price" required>
                            <input type="number" placeholder="Rental price" required>
                            <input type="number" placeholder="Quantity" required>
                            <div>
                                <button class="rounded" type="button">Add</button>
                                <button class="rounded" type="button">Cancel</button>
                            </div>
                            <button class="rounded" type="submit">Confirm</button>
                        </form>
                        <div class="alert">
                            <div class="additional-symbol"><p>+</p></div>
                            <p>Item added</p>
                        </div>
                        <div class="alert">
                            <div class="update-symbol"><p>↻</p></div>
                            <p>Item updated</p>
                        </div>
                        <div class="alert">
                            <div class="attention-symbol"><p>-</p></div>
                            <p>Item removed</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>