1. Centralize `requestAnimationFrame` loop in `ui.js`
   - Create `updateParticlesLoop()` that iterates backward through `activeParticles` array using `while(i--)` to handle style updates and removal of particles in a single loop.
   - Update `spawnParticle()` to push a state object `{element, startTime, duration, maxOpacity}` to `activeParticles` instead of creating individual `requestAnimationFrame` loops for each particle.
   - Start the central loop from `spawnParticle()` if it's not already running, and stop it when `activeParticles` is empty.
   - Update `initParticleSystem()` to track and clear `particleLoopId` and `particleIntervalId` to avoid duplicate loops upon re-initialization.
2. Create `.jules/bolt.md` journal entry
   - Document the performance learning: multiple DOM elements running individual `requestAnimationFrame` loops cause high GC overhead and frame drops, and should be centralized into a single shared loop.
3. Run verification test suite
   - Serve the background static server on port 8080.
   - Execute visual tests with `python3 verification/verify.py` and ensure they pass.
   - Terminate the background server and verify no regressions have been introduced visually.
4. Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done.
5. Submit PR
   - Push to a new branch with a Bolt-styled PR title and summary explaining the "What, Why, Impact, and Measurement".
