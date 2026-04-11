## 2024-05-24 - [Centralized RequestAnimationFrame]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node in vanilla JS causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array.
