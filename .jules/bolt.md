## 2024-07-04 - [Centralize requestAnimationFrame]
**Learning:** [Animating multiple elements with individual `requestAnimationFrame` loops per DOM node causes high garbage collection overhead and potential frame drops.]
**Action:** [Always centralize animations in a single `rAF` loop that iterates over a shared state array. When modifying arrays while iterating over them, use a reverse `while (i--)` loop to avoid index shifting bugs.]
