## 2025-01-20 - Centralizing requestAnimationFrame for Particle Animations
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in vanilla JavaScript applications.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Store state objects (e.g., `{element, startTime, duration, maxOpacity}`) in the array rather than direct DOM elements. Clear tracked loop IDs upon re-initialization to prevent duplicates.
