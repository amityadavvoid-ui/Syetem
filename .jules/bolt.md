## 2024-05-18 - [Centralized rAF for Animations]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JavaScript.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array instead of attaching loops to individual elements.
