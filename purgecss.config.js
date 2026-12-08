module.exports = {
  content: ["_site/**/*.html", "_site/**/*.js"],
  css: ["_site/assets/css/*.css"],
  output: "_site/assets/css/",
  skippedContentGlobs: ["_site/assets/**/*.html"],
  safelist: [
    "collapse",
    "collapsing",
    "show",
    "dropdown-menu",
    "dropdown-item",
    "table",
    "table-dark",
    "table-hover",
    "table-responsive",
    "af-tooltip",
    "af-popover",
    "font-weight-bold",
    "font-weight-medium",
    "font-weight-lighter",
    // medium-zoom injects these at runtime, so they never appear in the static
    // HTML PurgeCSS scans; without them the zoom overlay's z-index rule is purged
    // and page chrome (scroll-progress bar, ToC) bleeds through a zoomed image.
    "medium-zoom-overlay",
    "medium-zoom-image--opened",
    // NamuICT — 다크모드 전용 / 상태에 따라 붙는 클래스는 정적 HTML 에 안 나타나므로
    // purgecss 가 지운다. 직접 만든 것은 전부 지켜둔다.
    /^hero-/,
    /^post-card/,
    /^sf-/,
    /^site-foot/,
    /^nav-(mascot|github|lang)/,
    /^brand-/,
    /^notfound/,
    /^namu-/,
    /^header-bar/,
    /^cat-(bar|chip)$/,
    // JS 가 누른 알약에 붙인다. 정적 HTML 에는 '전체' 알약에만 있다.
    "is-active",
    "only-light",
    "only-dark",
  ],
};
