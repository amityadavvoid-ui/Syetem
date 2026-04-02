## 2024-05-23 - [Centralized requestAnimationFrame loop for particles]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Automatically stop the loop when the array is empty and restart it upon new calls.
