<script setup>
    import placeholderSvg from '../assets/placeholder.svg'
    import { toggleMenu } from '../main';
</script>

<template>
    <main>
        <aside class="menu-wrapper">
            <header>
                <h1>JLO'S BOUTIQUE</h1>
                <P>STORE MANAGEMENT</P>
            </header>
            <nav>
                <ul>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <b>Dashboard</b>
                    </li>
                    <li>
                        <img :src="placeholderSvg" alt="dashboard icon">
                        <RouterLink class="router-link" to="inventory">Inventory</RouterLink>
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
                    <h2>Page Section</h2>
                    <p>Signed in as: </p>
                </div>
                <button id="drop-down-button" v-on:click="toggleMenu">
                    <img :src="placeholderSvg" alt="drop-down">
                </button>
            </header>
            
            <div class="page-container">
                <div class="inner-container">
                    <div class="metric-wrapper">
                        <div class="metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Data</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Data</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Data</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                        <div class="metric-container">
                            <div>
                                <h4>value</h4>
                                <p>Data</p>
                            </div>
                            <img :src="placeholderSvg" alt="metric">
                        </div>
                    </div>

                    <div class="sales-history-wrapper">
                        <div class="sales-history-container">
                            <h3>graphs</h3>
                        </div>
                    </div>
                </div>

                <div class="notice-wrapper">
                    <div class="notice-container">
                        <h3>Attention Needed!</h3>
                        <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Accusantium aliquam natus rerum laudantium, atque dolore non error illo delectus consequatur perspiciatis qui placeat adipisci cumque? Tempora doloribus beatae amet dolores dicta, adipisci eaque optio velit, facere laborum reiciendis voluptate dolore ad? Suscipit, assumenda vitae praesentium ducimus sunt soluta enim ex inventore? Sint, vel? Doloribus assumenda est et facilis rerum inventore mollitia. Voluptas iste possimus temporibus quod quidem velit doloremque molestias, voluptate laboriosam veritatis ab blanditiis eveniet nemo aspernatur reprehenderit provident et, ipsum nostrum mollitia enim animi maiores! Voluptatem, natus quisquam cum recusandae laborum ut facere sint quam magnam nisi eveniet earum? Praesentium, molestias ullam, qui tenetur minima cumque esse, consequatur aliquam quibusdam recusandae officiis odio deleniti soluta. Beatae, sapiente nisi voluptatum veritatis quidem neque quod minus iste molestiae accusamus non animi architecto dignissimos dolorem deserunt omnis, tempore hic doloribus magni! Debitis perferendis suscipit possimus perspiciatis quidem illum commodi magni non nemo sed unde repellendus ut odio, consequatur quo vero deleniti in laudantium sint, aperiam quod amet repellat illo ipsa! Ab aut quo amet est asperiores consectetur excepturi voluptates eaque veniam perspiciatis! Nemo adipisci rem magnam laudantium atque. Temporibus amet, illo impedit blanditiis facilis laborum asperiores delectus similique, sapiente consequuntur obcaecati dignissimos dolorum. Iste laborum ex quos modi harum tenetur fugiat at itaque alias sit facere neque amet dolorem libero ut necessitatibus, aut nostrum accusantium voluptatum maxime voluptas temporibus dolores dolore? Doloribus assumenda pariatur expedita optio obcaecati repellendus consequatur excepturi incidunt, nemo deserunt numquam. Nihil voluptatibus saepe explicabo molestias sit adipisci reiciendis dolor alias cum quas numquam molestiae autem, necessitatibus pariatur recusandae sint quidem aspernatur possimus in odit iste cumque et soluta optio. Perspiciatis placeat eum natus dolore iure architecto numquam consequuntur sequi iste mollitia eveniet ullam, est, molestias sit, eos quisquam maxime aliquam quae possimus aperiam inventore quos non eius aut? Dolorem aliquam fugiat hic voluptatum quasi reprehenderit explicabo quisquam commodi? Quisquam qui sed, accusamus voluptatum rem id temporibus asperiores reprehenderit cum doloremque impedit laudantium, beatae explicabo nisi quis, accusantium facere inventore nulla dignissimos blanditiis? Ex, quo odio assumenda suscipit placeat totam quidem obcaecati nemo minima magnam, dicta eveniet odit tempore voluptatem pariatur ratione consectetur temporibus libero facilis esse, voluptatibus maiores delectus. Doloremque temporibus corrupti minus quasi reprehenderit eos iure fugiat iusto molestias, vero ullam quaerat dolor, et porro autem possimus, pariatur dolore. Nulla officiis ipsum molestias quidem recusandae, quam repudiandae. Cupiditate deleniti blanditiis accusamus, quidem nihil corporis voluptas laborum maxime dolores, assumenda, perspiciatis error nisi ducimus quaerat! Maiores commodi ratione ab architecto ipsa voluptatibus ut adipisci at. Quod modi veritatis accusamus, nulla culpa illo qui quisquam nesciunt quos. Quos, recusandae aut, labore consequatur alias ut mollitia totam eligendi cupiditate aliquam, optio possimus commodi explicabo accusantium hic reprehenderit unde in. Est, autem? Minima omnis maxime veritatis velit commodi quibusdam laudantium at voluptas doloremque. Adipisci officia minima quo libero illo ducimus labore tempore sit non iure, provident tenetur necessitatibus vero velit eaque voluptas voluptates veritatis in minus earum doloremque placeat consectetur. Pariatur non minus velit nostrum consectetur. Magnam blanditiis culpa voluptatum!</p>
                    </div>
                </div>
            </div>
        </section>
    </main>
</template>