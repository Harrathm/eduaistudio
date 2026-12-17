import json, re, os

base = r'E:\eduai-motion-studio-v3.8.1\output\identify-and-access-management'
sb_path = os.path.join(base, 'storyboard.json')
with open(sb_path, encoding='utf-8') as f:
    sb = json.load(f)

# Map scene ID to new duration (seconds)
new_durations = {}
for scene in sb['scenes']:
    new_durations[scene['id']] = scene['duration']

scenes_dir = os.path.join(base, 'scenes')

# Update each scene.json and each .tsx file
for scene in sb['scenes']:
    sid = scene['id']
    new_dur = scene['duration']
    new_frames = int(round(new_dur * 30))
    
    # Find the scene folder
    import glob
    sj_files = glob.glob(os.path.join(scenes_dir, f'{sid}-*', 'scene.json'))
    if not sj_files:
        print(f'WARNING: No scene.json found for {sid}')
        continue
    
    sj_path = sj_files[0]
    with open(sj_path, encoding='utf-8') as f:
        sj = json.load(f)
    
    # Update scene.json
    sj['durationSeconds'] = new_dur
    sj['durationFrames'] = new_frames
    
    # Update previewCommand and renderCommand - they don't change (composition ID same)
    # but output path is render/scenes/Sxx.mp4 which stays the same
    
    with open(sj_path, 'w', encoding='utf-8') as f:
        json.dump(sj, f, ensure_ascii=False, indent=2)
        f.write('\n')
    
    # Find the .tsx file
    tsx_files = glob.glob(os.path.join(
        r'E:\eduai-motion-studio-v3.8.1\engines\remotion2d\src\scenes',
        base.split(os.sep)[-1],  # identify-and-access-management
        f'{scene["id"].replace("S", "S")}_*.tsx'
    ))
    
    # Actually, the .tsx files are named like S01_hook.tsx, S02_objectives.tsx, etc.
    # Let's find by matching the scene id prefix
    tsx_dir = os.path.join(
        r'E:\eduai-motion-studio-v3.8.1\engines\remotion2d\src\scenes',
        'identify-and-access-management'
    )
    tsx_files = glob.glob(os.path.join(tsx_dir, f'{sid}_*.tsx'))
    
    for tsx_path in tsx_files:
        with open(tsx_path, encoding='utf-8') as f:
            content = f.read()
        
        # Update durationInFrames in the META object
        # Pattern: durationInFrames: OLD,
        new_content = re.sub(
            r'(durationInFrames:\s*)\d+',
            lambda m: f'{m.group(1)}{new_frames}',
            content
        )
        
        if new_content != content:
            with open(tsx_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f'Updated {tsx_path}: durationInFrames = {new_frames}')
        else:
            print(f'WARNING: Could not find durationInFrames in {tsx_path}')
    
    print(f'{sid}: duration={new_dur}s, frames={new_frames}')

print('\nAll scene.json and .tsx files updated.')
