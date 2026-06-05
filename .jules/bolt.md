## 2026-06-05 - Centralize Particle rAF Loops
**Learning:** Individual `requestAnimationFrame` loops per DOM node is an anti-pattern in vanilla JS particle systems (like the one in `ui.js`). It spawns too many concurrent loops and removing elements via `Array.filter()` causes high garbage collection overhead and frame drops.
**Action:** Always centralize animations in a single global `rAF` loop that iterates over a shared state array using a reverse `while (i--)` loop, tracking IDs properly so the loop can start when needed and stop when empty.
