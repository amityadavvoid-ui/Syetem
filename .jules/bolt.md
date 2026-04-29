## 2024-05-20 - Centralized rAF loops for multiple DOM elements
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array and stop the loop when the array is empty. Use reverse iteration (`while (i--)`) when modifying the array during iteration.
