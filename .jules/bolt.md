## 2026-06-29 - [Centralized rAF for Particles]
**Learning:** [Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.]
**Action:** [Always centralize animations in a single `rAF` loop that iterates over a shared state array. Use reverse while loops for efficient splice deletion]
