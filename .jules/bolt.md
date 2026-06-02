
## 2024-05-18 - Centralizing `requestAnimationFrame` for Performance
**Learning:** Animating multiple elements with individual `requestAnimationFrame` loops per DOM node is a vanilla JS performance anti-pattern. It causes high garbage collection overhead, function call bloat, and potential frame drops. Tracking a single central loop with reverse iteration (`while(i--)`) for array splicing avoids index shifting issues and offers significant CPU benefits.
**Action:** When working on particle or multi-object physics systems in Vanilla JS, always centralize the loop and use reverse array iteration to perform cleanups rather than individual rAF closures or `.filter()`.
