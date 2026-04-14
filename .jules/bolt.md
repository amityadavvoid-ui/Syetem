## 2024-05-24 - [Centralizing Animations for DOM Elements]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array.
