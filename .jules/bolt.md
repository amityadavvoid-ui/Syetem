## 2026-05-07 - Centralized Animation Loop
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node in vanilla JS causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array instead of relying on individual loops per DOM node.
