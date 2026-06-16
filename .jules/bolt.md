## 2024-06-16 - [Centralized RequestAnimationFrame in Vanilla JS]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array instead of attaching separate loops to each element. Use a reverse `while` loop when modifying arrays during iteration.
