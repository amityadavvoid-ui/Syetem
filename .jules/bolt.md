## 2026-05-17 - Centralize Particle Animation Loop
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Automatically stop the loop when no elements need updating to save CPU cycles.
