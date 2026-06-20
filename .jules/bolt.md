## 2024-05-18 - [Centralized rAF Loop for Particles]
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops in Vanilla JS.
**Action:** Always centralize animations in a single `rAF` loop that iterates over a shared state array and stops running when the array is empty to save CPU. Use reverse `while(i--)` loop when removing array items to avoid index shifting bugs.
