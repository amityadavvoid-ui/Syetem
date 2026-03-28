## 2024-03-28 - Centralized Animation Loop
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Ensure the centralized loop automatically stops when `activeParticles` is empty to save CPU cycles, and restarts upon a new `spawnParticle()` call. Always clear tracked loop IDs (`particleLoopId`, `particleIntervalId`) upon re-initialization to prevent duplicates.
