## 2026-05-06 - [Centralize requestAnimationFrame for Particle Systems]
**Learning:** An individual `requestAnimationFrame` loop per DOM node causes high garbage collection overhead and potential frame drops when animating multiple elements.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Automatically stop the loop when empty to save CPU cycles.
