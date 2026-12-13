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
    import trash from '../assets/trash.svg'
    import edit from '../assets/edit.svg'

    import { onMounted, reactive, toRaw, ref } from 'vue'
    import { useRouter } from 'vue-router'
    import { toggleSection, getRequest, postRequest, putRequest, deleteRequest } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/inventory`
    const router = useRouter()
    const errorMessage = ref(null)

    const username = ref('')
    const role = ref('')
    const notices = ref(0)
    const metrics = ref(null)
    const items = ref(null)

    const initialForm = () => ({
        id: '0',
        item_name: '',
        category: '',
        type: '',
        selling_price: '',
        rental_price: '',
        quantity: '',
        stock_threshold: ''
    })

    const formData = reactive(initialForm());
    const newItems = ref([])
    const inventoryOption = ref('all')
    const payload = ref(null)
    const submitType = ref('add')
    const targetId = ref(null)
    const itemCount = ref(0)

    function addItemToList() {
        console.log('adding')
        const isEmpty = Object.values(formData).some(value => value === null || value === undefined || String(value).trim() === '')
        if (!isEmpty) {
            console.log('not empty')
            newItems.value.push({ ...formData })
            itemCount.value += 1
        }
    }

    function resetForm() {
        Object.assign(formData, initialForm())
        newItems.value = []
        itemCount.value = 0  
        submitType.value = 'add'  
        targetId.value = null
    }

    function updateItem(item) {
        submitType.value = 'update'
        formData.item_name = item.name
        formData.category = item.category
        formData.type = item.type
        formData.selling_price = item.selling_price
        formData.rental_price = item.rental_price
        formData.quantity = item.quantity_in_hand
        formData.stock_threshold = item.item_threshold
        formData.id = item.id   
    }

    async function filterOption() {
        payload.value = { option: inventoryOption.value }
        const { data, error } = await postRequest(address, toRaw(payload.value))

        if (data.value && !error.value) {
            items.value = data.value.list
        } else {
            errorMessage.value = error.value
        }
    }

    function submissionType(type) {
        if (type === 'add') {
            handleAddItem()
        } else {
            handleUpdateItem()
        }
        resetForm()
    }

    const fetchItems = async () => {
        console.log('processing')
        const { data, error } = await getRequest(address)        
        if (data.value && !error.value) {
            username.value = data.value.userName
            role.value = data.value.userRole
            metrics.value = data.value.metrics
            notices.value = data.value.notices
            items.value = data.value.list
        } else {
            errorMessage.value = error.value
        }
    }

    const handleUpdateItem = async () => {
        payload.value = { items: formData }
        const { error } = await putRequest(address, toRaw(payload.value))
        
        if (error.value) {
            errorMessage.value = error.value
        }
        await fetchItems()
    }

    const handleAddItem = async () => {
        payload.value = { items: newItems.value }
        const { error } = await postRequest(address, toRaw(payload.value))
        
        if (error.value) {
            errorMessage.value = error.value
        }
        await fetchItems()
    }

    const handleDeleteItem = async (id) => {
        payload.value = id
        const { error } = await deleteRequest(address, toRaw(payload.value))

        if (error.value) {
            errorMessage.value = error.value
        }
        await fetchItems()
    }

    onMounted(async () => {
        const { data, error } = await getRequest(address)        
        if (data.value && !error.value) {
            username.value = data.value.userName
            role.value = data.value.userRole
            metrics.value = data.value.metrics
            notices.value = data.value.notices
            items.value = data.value.list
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
                        <b>Inventory</b>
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
                    <h2>Inventory Management</h2>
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
                                <h4>{{ metrics?.instock }}</h4>
                                <p>IN STOCK</p>
                            </div>
                            <img :src="inventorySvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.outstock }}</h4>
                                <p>OUT STOCK</p>
                            </div>
                            <img :src="inventorySvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.lowstock }}</h4>
                                <p>LOW STOCK</p>
                            </div>
                            <img :src="inventorySvg" alt="metric">
                        </div>
                        <div class="rounded metric-container">
                            <div>
                                <h4>{{ metrics?.all }}</h4>
                                <p>TOTAL STOCK</p>
                            </div>
                            <img :src="inventorySvg" alt="metric">
                        </div>
                    </div>

                    <div class="table-wrapper">
                        <div class="table-container">
                            <div>
                                <h3>Inventory Stocks</h3>
                                <select v-model="inventoryOption" v-on:change="filterOption()">
                                    <option value="all" disabled selected>Filter</option>
                                    <option value="all">All</option>
                                    <option value="instock">In stock</option>
                                    <option value="outstock">Out stock</option>
                                    <option value="lowstock">Low stock</option>
                                </select>
                            </div>
                            <table v-if="items">
                                <thead>
                                    <tr>
                                        <th>Item id</th>
                                        <th>Item name</th>
                                        <th>Available</th>
                                        <th>Status</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr v-for="item in items">
                                        <td>{{ item.id }}</td>
                                        <td>{{ item.name }}</td>
                                        <td>{{ item.quantity_in_hand }}</td>
                                        <td>{{ item.status }}</td>
                                        <td class="action-buttons">
                                            <div>
                                                <button class="rounded" @click="updateItem(item)" id="update-button"><img :src="edit" alt="actions"></button>
                                                <button class="rounded" v-on:click="handleDeleteItem({ item_id: item.id })" id="delete-button"><img :src="trash" alt="actions"></button>                                            
                                            </div>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                            <p v-else>No item in found in stock.</p>
                        </div>
                    </div>
                </div>

                <div class="form-wrapper">
                    <div class="form-container">
                        <h3 v-if="submitType === 'add'">Add New Item to Inventory</h3>
                        <h3 v-else>Update Item</h3>
                        <form @submit.prevent="submissionType(submitType)">
                            <label for="itemName">Item Name</label>
                            <input v-model="formData.item_name" type="text" placeholder="(e.g., Blouse, etc.)" required>
                            <div>
                                <select class="rounded" v-model="formData.category" required>
                                    <option value="" disabled selected>Category</option>
                                    <option value="DRESS">Dress</option>
                                    <option value="ACCESSORY">Accessories</option>
                                    <option value="OTHERS">Others</option>
                                </select>
                                <select class="rounded" v-model="formData.type" required>
                                    <option value="" disabled selected>Item type</option>
                                    <option value="RETAIL">Retail</option>
                                    <option value="RENTAL">Rental</option>
                                    <option value="BOTH">Both</option>
                                </select>
                            </div>
                            <label for="unitPrice">Unit Price:</label>
                            <input type="number" v-model="formData.selling_price" placeholder="₱0.00" required>
                            <label for="rentalPrice">Rental Price:</label>
                            <input type="number" v-model="formData.rental_price" placeholder="₱0.00" required>
                            <label for="inHand">Item in hand:</label>
                            <input type="number" v-model="formData.quantity" placeholder="Currently in hand" required>
                            <label for="inHand">Item threshold:</label>
                            <input type="number" v-model="formData.stock_threshold" placeholder="When to notify if low" required>
                            <div>
                                <button class="rounded" v-if="submitType === 'add'" @click="addItemToList()" type="button">Add</button>
                                <button class="rounded" @click="resetForm()" type="button">Cancel</button>
                            </div>
                            <button :disabled="itemCount < 1 && submitType === 'add'" class="rounded" type="submit">Confirm</button>
                        </form>
                        <p v-if="itemCount > 0">Items to add: {{ itemCount }}</p>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>