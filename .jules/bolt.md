## 2024-05-03 - [Vanilla JS Animation Anti-pattern]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Iterate backwards using `while (i--)` when removing elements to avoid index shifting bugs.
