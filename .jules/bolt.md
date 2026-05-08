## 2024-05-24 - Vanilla JS Particle Animation Bottleneck
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array instead of attaching a separate loop to each element.
