## 2024-06-25 - [Vanilla JS Animation Performance]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Track state objects instead of directly polling DOM elements to minimize read/write layout thrashing, and use a reverse `while (i--)` loop for cleanup to avoid array index shifting bugs.
