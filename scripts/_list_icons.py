import os
base = r'C:\Users\fuji\Desktop\styles\cinematic-quote'
for root, dirs, files in os.walk(base):
    for f in files:
        print(os.path.join(root, f))
