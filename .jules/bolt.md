## 2024-05-25 - Particle Animation Anti-Pattern
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node in vanilla JS causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array, storing state objects instead of direct DOM elements. Ensure to clean up loops and intervals during re-initialization to prevent duplicates.
