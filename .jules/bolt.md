## 2026-03-29 - Centralize Particle requestAnimationFrame Loops
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in Vanilla JS.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Cleanly stop the loop when the array is empty to save CPU cycles. Clear tracked loop IDs upon re-initialization.
