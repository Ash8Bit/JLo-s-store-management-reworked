<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { RouterLink } from 'vue-router';
</script>

<template>
    <main>
        <section class="login-wrapper">
            <div class="rounded login-container">
                <h2>Forgot Password? No Problem!</h2>
                <p>Request management to retrieve your password</p>
                <form>
                    <label for="name">Enter Name:</label>
                    <input type="text" placeholder="(e.g., Juan Dela Cruz)">
                    <label for="userName">Enter Username:</label>
                    <input type="text" placeholder="(e.g., anton69)">
                    <label for="userEmail">Enter Email:</label>
                    <input type="text" placeholder="(e.g., juan@gmail.com)">
                    <div>
                        <button class="rounded" type="submit">Request now</button>
                        <button class="rounded" type="submit">Cancel request</button>
                    </div>
                </form>
            </div>
            <div>
                <p>Reworked pre-alpha version: 1.0</p>
            </div>
        </section>
        <section class="message-wrapper">
            <div class="rounded message-container">
                <h1>Request Sent!</h1> 
                <p>Please wait for your response</p>
                <RouterLink class="router-link" to="login">Return to login page</RouterLink>
            </div>
        </section>
    </main>
</template>