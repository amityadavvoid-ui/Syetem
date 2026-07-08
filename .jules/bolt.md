## 2024-05-24 - [Centralize requestAnimationFrame]
**Learning:** [Vanilla JS Particle Systems] Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Iterate backwards using `while (i--)` to safely remove expired elements from the array without breaking loop indices.
