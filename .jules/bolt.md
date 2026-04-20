## 2026-04-20 - Centralize requestAnimationFrame loops
**Learning:** Animating multiple elements (like particle systems) with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array instead of attaching a separate loop to each element. Store state objects instead of direct DOM references to minimize overhead.
