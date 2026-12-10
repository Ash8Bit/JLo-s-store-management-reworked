<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { RouterLink } from 'vue-router';
</script>

<template>
    <main>
        <section class="login-wrapper">
            <div class="rounded login-container">
                <h2>JLO'S STORE MANAGEMENT</h2>
                <p>Sign in to manage store</p>
                <form>
                    <input class="rounded" type="text" placeholder="Username">
                    <input class="rounded" type="password" placeholder="Password">
                    <div>
                        <label for="remember-user">
                            <input type="checkbox">
                            Remember me
                        </label>
                        <RouterLink class="router-link" to="">Forgot password?</RouterLink>
                    </div>
                    <div class="alert">
                        <img :src="placeholderSvg" alt="error">
                        <div>
                            <h3>Error</h3>
                            <p>Value</p>
                        </div>
                    </div>
                    <button class="rounded" type="submit">Sign in</button>
                    <strong>Staffs only!</strong>
                </form>
                <RouterLink to="/store/dashboard">move</RouterLink>
            </div>
        </section>
    </main>
</template>