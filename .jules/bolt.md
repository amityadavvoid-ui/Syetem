## 2026-05-04 - [Performance optimization: Centralized Request Animation Frame (rAF) loop]
**Learning:** Animating multiple DOM elements with individual `requestAnimationFrame` loops in vanilla JS creates high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations into a single `rAF` loop that iterates over a shared state array to improve performance and avoid memory leaks.
