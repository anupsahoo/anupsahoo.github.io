// Tailwind 3 through PostCSS. Astro's Vite reads this file; the old @astrojs/tailwind integration
// does not support Astro 7.
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
