import json, glob, os

base = r'E:\eduai-motion-studio-v3.8.1\output\identify-and-access-management\scenes'

# Correct composition IDs matching the META objects in .tsx files
correct_ids = {
    'S01': 'identify-and-access-management-s01-hook',
    'S02': 'identify-and-access-management-s02-objectives',
    'S03': 'identify-and-access-management-s03-concept',
    'S04': 'identify-and-access-management-s04-comparison',
    'S05': 'identify-and-access-management-s05-concept',
    'S06': 'identify-and-access-management-s06-process',
    'S07': 'identify-and-access-management-s07-comparison',
    'S08': 'identify-and-access-management-s08-quiz',
    'S09': 'identify-and-access-management-s09-process',
    'S10': 'identify-and-access-management-s10-summary',
    'S11': 'identify-and-access-management-s11-outro',
}

for sj_path in glob.glob(os.path.join(base, '*', 'scene.json')):
    with open(sj_path, encoding='utf-8') as f:
        sj = json.load(f)
    
    scene_id = sj.get('sceneId', '')
    if scene_id in correct_ids:
        correct = correct_ids[scene_id]
        current = sj.get('engineSpecific', {}).get('compositionId', '')
        if current != correct:
            sj['engineSpecific']['compositionId'] = correct
            # Also update previewCommand and renderCommand
            old_comp = current
            sj['previewCommand'] = sj['previewCommand'].replace(old_comp, correct)
            sj['renderCommand'] = sj['renderCommand'].replace(old_comp, correct)
            
            with open(sj_path, 'w', encoding='utf-8') as f:
                json.dump(sj, f, ensure_ascii=False, indent=2)
                f.write('\n')
            print(f'Fixed {scene_id}: {current} -> {correct}')
        else:
            print(f'OK: {scene_id} already correct ({correct})')
    else:
        print(f'WARNING: No correct ID mapping for {scene_id}')

print('\nAll composition IDs fixed.')
