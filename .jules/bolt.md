## 2026-04-23 - Vanilla JS requestAnimationFrame Anti-Pattern
**Learning:** Attaching individual `requestAnimationFrame` loops to multiple DOM elements (e.g., in a particle system) causes high garbage collection overhead and potential frame drops. The initial code spawned 25 particles, each running its own unbounded rAF cycle.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared array of state objects, modifying all elements at once. Ensure the loop stops when the array is empty.
