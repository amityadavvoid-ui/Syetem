## 2024-05-24 - [Animation Loop Optimization]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JavaScript. Additionally, when modifying arrays while iterating over them (e.g. `activeParticles.splice(i, 1)`), using a reverse `while (i--)` loop is a preferable micro-optimization over using `Array.filter` to avoid index shifting bugs.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array.
