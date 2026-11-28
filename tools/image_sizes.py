"""Writes src/data/image-sizes.json (width/height of every image in public/media) for the project page layouts.
Run after adding images: python3 tools/image_sizes.py"""
import json, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
out = {}
for f in sorted((root / 'public' / 'media').rglob('*')):
    if f.suffix.lower() in ('.webp', '.jpg', '.jpeg', '.png'):
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout.strip()
        try:
            w, h = map(int, r.split(',')[:2]); out['/' + str(f.relative_to(root / 'public')).replace('\\', '/')] = [w, h]
        except ValueError:
            pass
(root / 'src' / 'data' / 'image-sizes.json').write_text(json.dumps(out, indent=0))
print(len(out), 'images')
