## 2024-05-24 - Centralize requestAnimationFrame loops for particles
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. When modifying arrays while iterating over them in vanilla JavaScript (e.g., `activeParticles.splice(i, 1)`), use a reverse `while (i--)` loop to avoid index shifting bugs. This is a preferable micro-optimization over using Array.filter.
