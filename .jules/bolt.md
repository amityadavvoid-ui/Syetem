## 2024-05-24 - Centralize requestAnimationFrame loops for particles
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array. Track loop and interval IDs to prevent duplicates and auto-stop loops when empty to save CPU cycles.
