## 2024-04-25 - Performance Anti-pattern: Multiple requestAnimationFrame Loops
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JS.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Update array states backwards `while(i--)` to avoid index shifts during removals.
