## 2024-05-24 - Centralized requestAnimationFrame for DOM Animations
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JS.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Store state objects rather than directly manipulating un-tracked DOM nodes to improve frame stability and prevent memory leaks. Also, clear previous loop and interval IDs upon re-initialization.
