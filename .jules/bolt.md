## 2024-04-26 - [Refactored multiple requestAnimationFrame instances to single loop]
**Learning:** Animating multiple DOM elements with individual `requestAnimationFrame` loops per element causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `requestAnimationFrame` loop that iterates over a shared state array. Update state objects inside the array rather than calling multiple independent loops.
