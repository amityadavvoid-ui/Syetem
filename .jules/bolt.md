
## 2024-05-20 - Centralized requestAnimationFrame for Particles
**Learning:** Animating multiple particles using individual `requestAnimationFrame` loops in Vanilla JS causes high garbage collection overhead and potential frame drops. Each closure creates independent states that the browser struggles to optimize.
**Action:** Always centralize animations into a single `requestAnimationFrame` loop that iterates over a shared state array (like `activeParticles`). Ensure the loop pauses automatically when the state array is empty to save CPU cycles.
