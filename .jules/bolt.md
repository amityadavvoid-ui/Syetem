## 2024-05-24 - [Performance Anti-pattern Fixed: Centralized Animations]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array (rather than direct DOM elements). Also ensure tracked loop IDs are cleared upon re-initialization to prevent duplicates.
