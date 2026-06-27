## 2024-05-24 - Centralized requestAnimationFrame for Particles
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and frame drops in this vanilla JS app.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array, storing state objects instead of direct DOM elements, and using a reverse `while (i--)` loop for safe deletion without index shifting.
