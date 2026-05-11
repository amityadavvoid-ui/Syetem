## 2024-05-11 - [Centralize requestAnimationFrame Loops]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Clean up the loop when the array is empty to save CPU.
