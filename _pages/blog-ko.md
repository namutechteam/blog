---
layout: default
permalink: /ko/blog/
title: 블로그
nav: true
nav_order: 1
lang: ko
alt_url: /blog/
---

<div class="post">

  <div class="header-bar">
    <h1>연구 블로그</h1>
    <h2>우리가 만든 것과 알아낸 것</h2>
  </div>

  {% include category_bar.liquid lang='ko' %}

  {% include latest_posts.liquid lang='ko' limit=100 %}

</div>
