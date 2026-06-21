## 2024-05-18 - Centralized rAF for Particle Systems
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JavaScript.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Track the animation loop IDs and clear them on re-initialization.
