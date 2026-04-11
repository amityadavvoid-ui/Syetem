const fs = require('fs');
const uiCode = fs.readFileSync('ui.js', 'utf8');

const regexMap = [
  { name: 'activeParticles', regex: /activeParticles\s*=\s*\[\];/g },
  { name: 'updateParticlesLoop', regex: /function updateParticlesLoop/ },
  { name: 'requestAnimationFrame', regex: /requestAnimationFrame/g },
  { name: 'particleLoopId', regex: /particleLoopId/g },
  { name: 'particleIntervalId', regex: /particleIntervalId/g }
];

regexMap.forEach(r => {
    const match = uiCode.match(r.regex);
    console.log(`${r.name}: ${match ? match.length : 0} matches`);
});
