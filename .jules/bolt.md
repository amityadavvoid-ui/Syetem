## 2024-05-24 - Centralized requestAnimationFrame Loops
**Learning:** Animating multiple DOM elements with individual `requestAnimationFrame` loops per node (like the initial particle system in `ui.js`) causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array of particle objects. Remember to clear tracked loop IDs (`particleLoopId`, `particleIntervalId`) upon re-initialization to prevent duplicates.
