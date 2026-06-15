## 2026-06-15 - [Centralize requestAnimationFrame loops]
**Learning:** Animating multiple elements with individual requestAnimationFrame loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single rAF loop that iterates over a shared state array. Use reverse while loops to modify the state array to avoid index shifting.
