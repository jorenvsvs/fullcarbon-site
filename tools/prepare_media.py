"""Builds web-ready media for the new site from ../fullcarbon-media (originals stay untouched)."""
import json, os, glob, shutil, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..'))          # WEBSITE 2027
SRC=os.path.join(ROOT,'fullcarbon-media')
OUT=os.path.join(ROOT,'site','public','media')
jobs=json.load(open(os.path.join(HERE,'media_jobs.json')))
done=skip=0; errors=[]
for j in jobs['images']:
    src=os.path.join(SRC,j['src']); dst=os.path.join(OUT,j['dst'])
    if os.path.exists(dst): skip+=1; continue
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    r=subprocess.run(['ffmpeg','-loglevel','error','-y','-i',src,'-vf',"scale='min(2000,iw)':-2",'-c:v','libwebp','-quality','80','-frames:v','1',dst])
    if r.returncode: errors.append(j['src'])
    else: done+=1
for v,dst in jobs['videos']:
    dst=os.path.join(OUT,dst); os.makedirs(os.path.dirname(dst),exist_ok=True)
    if os.path.exists(dst): skip+=1; continue
    if '/' in v: src=os.path.join(SRC,v)
    else:
        c=sorted(glob.glob(os.path.join(SRC,'videos',f'*{v}*.mp4')))
        if not c: errors.append('video '+v); continue
        src=c[-1]
    shutil.copy2(src,dst); done+=1
ld=os.path.join(OUT,'lottie'); os.makedirs(ld,exist_ok=True)
for f in glob.glob(os.path.join(SRC,'lottie','*.json')):
    shutil.copy2(f,os.path.join(ld,os.path.basename(f)))
shutil.copy2(os.path.join(HERE,'product-imagery.json'),os.path.join(ld,'product-imagery.json'))
print('done',done,'skipped',skip,'errors',errors)
