## 2024-05-24 - [Centralized rAF for Particle System]
**Learning:** Animating multiple DOM elements with individual `requestAnimationFrame` loops per element causes high garbage collection overhead and potential frame drops in Vanilla JS.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array. Store state objects instead of directly pushing DOM elements into arrays to track lifetimes.
