## 2026-05-31 - [Vanilla JS Animation Performance]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops, especially as element counts increase.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Store state objects rather than direct DOM elements inside tracking arrays.
