import re

with open('ui.js', 'r') as f:
    content = f.read()

# Replace the variables
content = content.replace("let activeParticles = [];", """let activeParticles = [];
let particleLoopId = null;
let particleIntervalId = null;

function updateParticlesLoop() {
  if (activeParticles.length === 0) {
    particleLoopId = null;
    return;
  }

  const now = Date.now();
  let i = activeParticles.length;

  while (i--) {
    const particleState = activeParticles[i];
    const { element, startTime, duration, maxOpacity } = particleState;
    const elapsed = now - startTime;
    const progress = elapsed / duration;

    if (progress >= 1) {
      // End of life
      if (element.parentNode) element.parentNode.removeChild(element);
      activeParticles.splice(i, 1);
      continue;
    }

    // Opacity Logic: Fade in -> Sustain -> Fade out
    let currentOpacity = 0;
    if (progress < 0.1) { // Fast fade in (10%)
      currentOpacity = (progress / 0.1) * maxOpacity;
    } else if (progress < 0.9) { // Long sustain (80%)
      currentOpacity = maxOpacity;
    } else { // Fade out (10%)
      currentOpacity = maxOpacity * (1 - (progress - 0.9) / 0.1);
    }

    // Movement Logic: Rise across ENTIRE screen (100vh + buffer)
    // Start at -10vh, move up by 120vh to clear top
    const moveY = -1 * (progress * 120);

    element.style.opacity = currentOpacity;
    element.style.transform = `translateY(${moveY}vh)`;
  }

  particleLoopId = requestAnimationFrame(updateParticlesLoop);
}""")

# Replace spawnParticle implementation
old_spawn = """function spawnParticle() {
  if (activeParticles.length >= PARTICLE_CAP) return;

  const container = document.getElementById('bgParticles');
  if (!container) return;

  const tier = getNumericTier(); // 1, 2, or 3
  const particle = document.createElement('div');
  particle.className = 'crystal-particle';

  // Randomize size
  const size = Math.random() * 3 + 2; // 2px to 5px
  particle.style.width = size + 'px';
  particle.style.height = size + 'px';

  // Origin: BELOW the viewport
  particle.style.left = Math.random() * 100 + '%';
  particle.style.bottom = '-10vh';

  // Tier-based settings
  let duration, maxOpacity, speedMultiplier;
  if (tier === 3) { // Grim Reaper: Bright, ceremonial, authoritative
    duration = 20000;
    maxOpacity = 0.8;
    speedMultiplier = 0.5; // Slow rise
  } else if (tier === 2) { // Shadow Monarch: Darker, heavy
    duration = 15000;
    maxOpacity = 0.6;
    speedMultiplier = 0.7;
  } else { // Tier 1: Faint, sparse
    duration = 12000;
    maxOpacity = 0.4;
    speedMultiplier = 1.0; // Faster
  }

  // Initial state
  particle.style.opacity = '0';
  particle.style.transform = 'translateY(0)';

  container.appendChild(particle);
  activeParticles.push(particle);

  // Lifecycle Animation Loop
  let startTime = Date.now();

  function update() {
    const now = Date.now();
    const elapsed = now - startTime;
    const progress = elapsed / duration;

    if (progress >= 1) {
      // End of life
      if (particle.parentNode) particle.parentNode.removeChild(particle);
      activeParticles = activeParticles.filter(p => p !== particle);
      return;
    }

    // Opacity Logic: Fade in -> Sustain -> Fade out
    let currentOpacity = 0;
    if (progress < 0.1) { // Fast fade in (10%)
      currentOpacity = (progress / 0.1) * maxOpacity;
    } else if (progress < 0.9) { // Long sustain (80%)
      currentOpacity = maxOpacity;
    } else { // Fade out (10%)
      currentOpacity = maxOpacity * (1 - (progress - 0.9) / 0.1);
    }

    // Movement Logic: Rise across ENTIRE screen (100vh + buffer)
    // Start at -10vh, move up by 120vh to clear top
    const moveY = -1 * (progress * 120);

    particle.style.opacity = currentOpacity;
    particle.style.transform = `translateY(${moveY}vh)`;

    requestAnimationFrame(update);
  }

  requestAnimationFrame(update);
}"""

new_spawn = """function spawnParticle() {
  if (activeParticles.length >= PARTICLE_CAP) return;

  const container = document.getElementById('bgParticles');
  if (!container) return;

  const tier = getNumericTier(); // 1, 2, or 3
  const particle = document.createElement('div');
  particle.className = 'crystal-particle';

  // Randomize size
  const size = Math.random() * 3 + 2; // 2px to 5px
  particle.style.width = size + 'px';
  particle.style.height = size + 'px';

  // Origin: BELOW the viewport
  particle.style.left = Math.random() * 100 + '%';
  particle.style.bottom = '-10vh';

  // Tier-based settings
  let duration, maxOpacity, speedMultiplier;
  if (tier === 3) { // Grim Reaper: Bright, ceremonial, authoritative
    duration = 20000;
    maxOpacity = 0.8;
    speedMultiplier = 0.5; // Slow rise
  } else if (tier === 2) { // Shadow Monarch: Darker, heavy
    duration = 15000;
    maxOpacity = 0.6;
    speedMultiplier = 0.7;
  } else { // Tier 1: Faint, sparse
    duration = 12000;
    maxOpacity = 0.4;
    speedMultiplier = 1.0; // Faster
  }

  // Initial state
  particle.style.opacity = '0';
  particle.style.transform = 'translateY(0)';

  container.appendChild(particle);

  // Store state object instead of DOM element
  activeParticles.push({
    element: particle,
    startTime: Date.now(),
    duration,
    maxOpacity
  });

  // Start central loop if not running
  if (!particleLoopId) {
    particleLoopId = requestAnimationFrame(updateParticlesLoop);
  }
}"""

content = content.replace(old_spawn, new_spawn)

# Replace initParticleSystem
old_init = """function initParticleSystem() {
  const container = document.getElementById('bgParticles');
  if (container) container.innerHTML = '';

  setInterval(() => {
    const tier = getNumericTier();
    // Spawn chance
    let spawnChance = 0.3;
    if (tier === 3) spawnChance = 0.5;
    if (tier === 2) spawnChance = 0.4;

    if (Math.random() < spawnChance) {
      spawnParticle();
    }
  }, 800);
}"""

new_init = """function initParticleSystem() {
  const container = document.getElementById('bgParticles');
  if (container) container.innerHTML = '';

  // Clear any existing loops/intervals upon re-initialization
  if (particleLoopId) {
    cancelAnimationFrame(particleLoopId);
    particleLoopId = null;
  }
  if (particleIntervalId) {
    clearInterval(particleIntervalId);
  }
  activeParticles = [];

  particleIntervalId = setInterval(() => {
    const tier = getNumericTier();
    // Spawn chance
    let spawnChance = 0.3;
    if (tier === 3) spawnChance = 0.5;
    if (tier === 2) spawnChance = 0.4;

    if (Math.random() < spawnChance) {
      spawnParticle();
    }
  }, 800);
}"""

content = content.replace(old_init, new_init)

with open('ui.js', 'w') as f:
    f.write(content)
