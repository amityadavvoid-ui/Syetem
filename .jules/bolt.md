## 2024-06-28 - Centralized Animation Loop in ui.js
**Learning:** Found a performance anti-pattern in `ui.js`: animating multiple elements with individual `requestAnimationFrame` loops per DOM node. This causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array instead of attaching multiple `rAF` loops to individual elements.
