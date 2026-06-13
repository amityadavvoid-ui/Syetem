## $(date +%Y-%m-%d) - [Centralize requestAnimationFrame Loops]
**Learning:** Animating multiple elements with individual requestAnimationFrame loops per DOM node causes high garbage collection overhead and potential frame drops. Also, modifying arrays while iterating over them in vanilla JavaScript using Array.filter is less performant than using a reverse while(i--) loop.
**Action:** Always centralize animations in a single rAF loop that iterates over a shared state array. Use reverse while loops to remove array items safely without shifting bugs.
