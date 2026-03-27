## 2024-03-24 - Centralized rAF for UI Particles
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in Vanilla JS environments.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Stop the loop when the array is empty to save CPU cycles, and restart it when a new element is spawned. Ensure to clear tracked loop IDs (`particleLoopId`, `particleIntervalId`) upon re-initialization to prevent duplicate interval execution.
