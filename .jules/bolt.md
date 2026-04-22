## 2024-05-18 - [Centralized rAF for Particle Animations]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JS, an anti-pattern seen in the `spawnParticle` method.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array (e.g. `activeParticles`), rendering all state updates in one go and allowing the loop to pause when the array is empty.
