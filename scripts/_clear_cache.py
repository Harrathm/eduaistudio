import shutil, os
base = r'E:\eduai-motion-studio-v3.8.1\engines\remotion2d\node_modules'
for item in os.listdir(base):
    if item.startswith('.'):
        p = os.path.join(base, item)
        if os.path.isdir(p):
            shutil.rmtree(p)
            print(f'Deleted {p}')
print('Cache cleanup done')