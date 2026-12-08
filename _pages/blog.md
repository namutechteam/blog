---
layout: default
permalink: /blog/
title: Blog
nav: true
nav_order: 1
lang: en
alt_url: /ko/blog/
---

<div class="post">

  <div class="header-bar">
    <h1>{{ site.blog_name }}</h1>
    <h2>{{ site.blog_description }}</h2>
  </div>

  {% include category_bar.liquid lang='en' %}

  {% include latest_posts.liquid lang='en' limit=100 %}

</div>
