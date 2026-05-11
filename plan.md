1. Add variables `particleLoopId` and `particleIntervalId` at the top level of `ui.js`.
2. Rewrite `spawnParticle()` to push a state object to `activeParticles` instead of starting its own `requestAnimationFrame`.
3. Create `updateParticlesLoop()` that loops through `activeParticles` in reverse, updates each particle's transform and opacity, and splices out the ones that are done. If `activeParticles.length > 0`, it calls `particleLoopId = requestAnimationFrame(updateParticlesLoop)`. Otherwise, `particleLoopId = null`.
4. Update `initParticleSystem()` to clear existing loops (`clearInterval` and `cancelAnimationFrame`) before starting the new interval.
5. Visually verify the changes.
6. Create `.jules/bolt.md` and log the learning about centralizing `rAF` animations.
7. Run tests / verification script.
8. Complete pre commit steps to ensure proper testing, verification, review, and reflection are done.
