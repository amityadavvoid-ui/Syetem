## 2024-04-05 - Centralize Particle Animation Loops
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JS, especially when elements are spawned repeatedly.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array instead of having separate loops per particle.
