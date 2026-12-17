import fs from 'fs';
const path = 'E:\\eduai-motion-studio-v3.8.1\\output\\creation-cours-en-ligne\\voice\\voice.json';
const data = JSON.parse(fs.readFileSync(path, 'utf-8'));

console.log('=== ANALYSE COMPLETE SYNC-CHECK ===\n');

for (const scene of data.scenes) {
  const sceneId = scene.sceneId;
  const duration = scene.durationSeconds;
  const words = scene.words;
  const durationFrames = duration * 30;
  
  console.log(`\\n=== ${scene.sceneId} (durée:${duration}s, ${durationFrames} frames, ${words.length} mots) ===`);
  
  for (const word of words) {
    const onsetTarget = Math.round((word.start - 0.5) * 30);
    const exceeds = onsetTarget > durationFrames;
    const overflow = exceeds ? onsetTarget - durationFrames : 0;
    
    console.log(`  '${word.w}': start=${word.start.toFixed(3)} onset=${onsetTarget} frames=${durationFrames} dépasse=${exceeds ? 'OUI' + ' de ' + overflow + ' frames' : 'NON'}`);
  }
}