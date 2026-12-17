import shutil, os
base = r'E:\eduai-motion-studio-v3.8.1\engines\remotion2d\node_modules'
deleted = []
for item in os.listdir(base):
    if item.startswith('.'):
        p = os.path.join(base, item)
        if os.path.isdir(p):
            shutil.rmtree(p)
            print(f'Deleted {p}')
# Also delete any .cache at root of remotion2d
for root, dirs, files in os.walk(r'E:\eduai-motion-studio-v3.8.1\engines\remotion2d'):
    if 'node_modules' in root:
        continue
    for d in dirs:
        if d in ('.cache', '.remotion', '.vite'):
            p = os.path.join(root, d)
            shutil.rmtree(p)
            print(f'Deleted {p}')
print('Cache cleanup done')