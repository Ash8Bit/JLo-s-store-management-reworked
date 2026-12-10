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
                        <a class="router-link" href="#">Sign out</a>                        
                    </li>
                </ul>
            </nav>
        </aside>
        <section class="page-wrapper">
            <header>
                <div>
                    <h2>Transactions Management</h2>
                    <p>Signed in as: </p>
                </div>
                <button id="drop-down-button" v-on:click="toggleMenu">
                    <img :src="placeholderSvg" alt="drop-down">
                </button>
            </header>
            
            <div class="page-container">
                <div class="inner-container">
                    <div class="metric-wrapper">
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Completed</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Pending</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Due</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Total orders</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Orders and Transactions List</h3>
                                <select class="rounded">
                                    <option value="" disabled selected>Filter</option>
                                    <option value="complete">Completed</option>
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
                        </div>
                    </div>
                </div>

                <div class="form-wrapper">
                    <div class="form-container">
                        <h3>Add New Orders to Transaction</h3>
                        <p>Orders to add: </p>
                        <form>
                            <input type="number" placeholder="Customer id" required>
                            <input type="number" placeholder="Item id" required>
                            <input type="number" placeholder="Item quantity" required>
                            <div>
                                <button class="rounded" type="button">Add</button>
                                <button class="rounded" type="button">Cancel</button>
                            </div>
                            <button class="rounded" type="submit">Confirm</button>
                        </form>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>