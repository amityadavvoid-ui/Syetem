## 2024-05-30 - [Performance Anti-Pattern] Individual `requestAnimationFrame` Loops
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Centralize animations in a single `rAF` loop that iterates over a shared state array.
