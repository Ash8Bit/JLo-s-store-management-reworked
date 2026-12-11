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
                    <input type="text" placeholder="Username">
                    <input type="password" placeholder="Password">
                    <div>
                        <label for="remember-user">
                            <input type="checkbox">
                            Remember me
                        </label>
                        <RouterLink class="router-link" to="forgot">Forgot password?</RouterLink>
                    </div>
                    <div class="alert" style="display: none;">
                        <div class="attention-symbol">
                            <p>!</p>
                        </div>
                        <div>
                            <h3>Error</h3>
                            <p>Value</p>
                        </div>
                    </div>
                    <div class="alert">
                        <div class="warning-symbol">
                            <p>!</p>
                        </div>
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
             <div>
                <p>Reworked pre-alpha version: 1.0</p>
            </div>
        </section>
    </main>
</template>