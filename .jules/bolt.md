## 2024-05-17 - [Particle System Animation Refactor]
**Learning:** Using multiple `requestAnimationFrame` loops per DOM node (as seen in the original particle system) is a performance anti-pattern. It causes high overhead and potential frame drops due to managing individual loops for every particle.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array. Automatically stop the loop when there are no active particles to save CPU cycles.
