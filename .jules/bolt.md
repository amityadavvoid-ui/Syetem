## 2024-05-24 - [Centralize requestAnimationFrame]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Stop the loop when the array is empty and clear any tracked loop IDs upon re-initialization to prevent duplicates.
