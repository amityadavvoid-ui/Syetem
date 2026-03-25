## 2024-05-20 - Centralizing Particle Animation loop
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in Vanilla JS environments.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Stop the loop to conserve CPU when the state array is empty and properly clear any active tracking loop ids on initialization to prevent duplicates.
