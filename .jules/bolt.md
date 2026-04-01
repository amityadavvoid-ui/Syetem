## 2024-04-01 - Particle System Architecture

**Learning:** This vanilla JS codebase animates particles using requestAnimationFrame per DOM node, which is a significant performance anti-pattern. Spawning many individual rAF loops causes high garbage collection overhead and potential frame drops.

**Action:** Always centralize animations like particles into a single `requestAnimationFrame` loop that iterates over a shared state array. Furthermore, stop the loop when the array is empty to save CPU cycles.
