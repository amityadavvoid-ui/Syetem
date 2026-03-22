
## 2024-11-20 - [Centralized RequestAnimationFrame Loop]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Store DOM state variables ({ element, startTime, duration, etc }) in a centralized array, replacing inefficient individual closures.
