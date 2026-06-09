## 2024-05-30 - [Performance Anti-Pattern: Individual rAF loops]
**Learning:** Animating multiple elements with individual requestAnimationFrame loops per DOM node causes high garbage collection overhead and potential frame drops. Always centralize animations in a single rAF loop that iterates over a shared state array.
**Action:** Consolidate particle system updates into a single global loop.
