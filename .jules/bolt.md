## 2026-06-12 - Centralize requestAnimationFrame loop
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead.
**Action:** Centralize animations in a single `rAF` loop that iterates over a shared state array.
