import json

sb_path = r'E:\eduai-motion-studio-v3.8.1\output\identify-and-access-management\storyboard.json'
with open(sb_path, encoding='utf-8') as f:
    sb = json.load(f)

# New durations rounded to 0.5s based on actual audio (from voice report)
new_durations = {
    'S01': 10.0,
    'S02': 23.0,
    'S03': 53.0,
    'S04': 53.0,
    'S05': 51.5,
    'S06': 44.0,
    'S07': 48.0,
    'S08': 33.0,
    'S09': 46.0,
    'S10': 49.5,
    'S11': 11.5,
}

current_start = 0.0
total_duration = 0.0
for scene in sb['scenes']:
    sid = scene['id']
    scene['start'] = round(current_start, 1)
    scene['duration'] = new_durations[sid]
    current_start += new_durations[sid]
    total_duration += new_durations[sid]

sb['totalDuration'] = round(total_duration, 1)

with open(sb_path, 'w', encoding='utf-8') as f:
    json.dump(sb, f, ensure_ascii=False, indent=2)
    f.write('\n')

print(f'New total duration: {total_duration:.1f}s ({total_duration/60:.1f} min)')
print()
for scene in sb['scenes']:
    print(f"{scene['id']}: start={scene['start']}, duration={scene['duration']}")
