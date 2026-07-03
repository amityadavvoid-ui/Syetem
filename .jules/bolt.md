## 2024-05-18 - Centralized requestAnimationFrame Loops
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops, as it scales with the number of animated nodes.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array (and stores state objects rather than raw DOM elements).
