<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { ref } from 'vue';
    import { RouterLink } from 'vue-router'
    import { toggleSection } from '../main'

    const alertIsVisible = ref(true)
</script>

<template>
    <main>
        <section class="login-wrapper">
            <div class="rounded login-container">
                <img :src="placeholderSvg" alt="logo">
                <h2>JLO'S STORE MANAGEMENT</h2>
                <p>Staffs are required to sign in to manage store operations.</p>
                <form>
                    <label for="userName">Username:<input type="text" required></label>
                    <label for="password">Password:<input type="password" required></label>
                    <button class="rounded" type="submit">Sign in</button>
                    <button id="text-button" v-on:click="toggleSection('loginSection')" type="button">Forgot Password?</button>
                </form>
                <div class="alert" v-show="alertIsVisible">
                    <div class="attention-symbol"><p>!</p></div>
                    <div>
                        <h3>ERROR:</h3>
                        <p>Connection to database wasnt established</p>
                    </div>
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