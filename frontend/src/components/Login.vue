<script setup>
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
                        <RouterLink to="">Forgot password</RouterLink>
                    </div>
                    <input class="rounded" type="submit" value="Sign in">
                    <strong>Staff only!</strong>
                </form>
                <RouterLink to="/store/dashboard">move</RouterLink>
            </div>
        </section>
    </main>
</template>