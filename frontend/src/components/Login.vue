<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { useRouter } from 'vue-router'
    import { ref } from 'vue'
    import { toggleSection, getRequest, postRequest } from '../main'

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'
    const address = `${API_URL}/api/login`
    const router = useRouter()

    const errorMessage = ref(null)
    const username = ref('')
    const password = ref('')
    const isLoading = ref(false)
    
    const handleLogin = async () => {
        const payload ={
            username: username.value,
            password: password.value
        }
        const { data, error, loading } = await postRequest(address, payload)
        if (loading && !error.value) {
            isLoading.value = true
        }  

        if (data.value && !error.value) {
            router.push('/store/dashboard')
        } else {
            errorMessage.value = error.value
        }
    }
</script>

<template>
    <main>
        <section class="login-wrapper">
            <div class="rounded login-container">
                <img :src="placeholderSvg" alt="logo" style="display:none">
                <h2>JLO'S STORE MANAGEMENT</h2>
                <p>Staffs are required to sign in to manage store operations.</p>
                <form @submit.prevent="handleLogin">
                    <label for="userName">Username:<input v-model="username" type="text" required></label>
                    <label for="password">Password:<input v-model="password" type="password" required></label>
                    <button class="rounded" type="submit" value="sign in">Sign in</button>
                    <button id="text-button" v-on:click="toggleSection('loginSection')" type="button">Forgot Password?</button>
                </form>
                <p v-if="isLoading">Signing in...</p>
                <div class="alert" v-show="errorMessage">
                    <div class="attention-symbol"><p>!</p></div>
                    <p>{{ errorMessage }}</p>
                </div>
            </div>
        </section>
        <section class="forgot-password-wrapper">
            <div class="rounded forgot-password-container">
                <h2>Forgot Password?</h2>
                <p>Enter email to reset password</p>
                <form @submit.prevent="toggleSection('promptSection')">
                    <label for="userEmail">Email:<input type="text" required></label>
                    <button class="rounded" type="submit">Send now</button>
                    <button id="text-button" v-on:click="toggleSection('forgotSection')" type="button">Cancel request</button>
                </form>
            </div>
        </section>
        <section class="message-wrapper">
            <div class="rounded message-container">
                <h1>Request Sent!</h1> 
                <p>Please wait for your response</p>
                <button id="text-button" v-on:click="toggleSection('forgotSection')" type="button">Back to login</button>
            </div>
        </section>
    </main>
</template>