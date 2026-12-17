import os, json, glob

base = r'E:\eduai-motion-studio-v3.8.1\output\identify-and-access-management'
render_dir = os.path.join(base, 'render', 'scenes')

print('=== ملفات موجودة في render/scenes/ ===')
if os.path.exists(render_dir):
    for f in sorted(os.listdir(render_dir)):
        print(f'  {f}')
else:
    print('مجلد render/scenes/ غير موجود — سيتم إنشاؤه')

print()
print('=== حالة كل مشهد من storyboard.json ===')
sb_path = os.path.join(base, 'storyboard.json')
sb = json.load(open(sb_path, encoding='utf-8'))

os.makedirs(render_dir, exist_ok=True)

for s in sb['scenes']:
    sid = s['id']
    sj_files = glob.glob(os.path.join(base, 'scenes', f'{sid}-*', 'scene.json'))
    if not sj_files:
        print(f'{sid}: scene.json مفقود — لا يمكن الرصد')
        continue
    sj = json.load(open(sj_files[0], encoding='utf-8'))
    status = sj.get('status', '?')
    comp = sj.get('engineSpecific', {}).get('compositionId', '?')
    render_file = os.path.join(render_dir, f'{sid}.mp4')
    rendered = 'موجود ✅' if os.path.exists(render_file) else 'ب bisogno للرصد ❌'
    print(f'{sid}: scene.json={status}, compositionId={comp}, render={rendered}')
