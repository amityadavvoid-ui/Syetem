## 2024-05-09 - Centralized RequestAnimationFrame Loops
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node in Vanilla JS causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array (storing objects with start times/duration instead of DOM elements directly).
