## 2024-04-19 - [Centralize Particle Animation Loops]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JS.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Automatically stop the loop when no particles are active to save CPU cycles. Clear loop IDs (`particleLoopId`, `particleIntervalId`) upon re-initialization to prevent duplicates.
