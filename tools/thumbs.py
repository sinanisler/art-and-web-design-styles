#!/usr/bin/env python3
"""Makes assets/thumbs/<slug>.webp from every example page.
Usage: python3 tools/thumbs.py /path/to/chrome [slug ...]   (needs Pillow)"""
import os,subprocess,sys,tempfile
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
chrome=sys.argv[1];slugs=sys.argv[2:] or sorted(os.listdir(R+'/styles'))
os.makedirs(R+'/assets/thumbs',exist_ok=True)
for s in slugs:
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([chrome,'--headless','--no-sandbox','--hide-scrollbars','--force-prefers-reduced-motion','--allow-file-access-from-files','--window-size=1280,800','--virtual-time-budget=5000',f'--screenshot={t}/a.png',f'file://{R}/styles/{s}/index.html?bare'],check=True,capture_output=True,timeout=60)
        im=Image.open(t+'/a.png').convert('RGB').crop((0,0,1280,800))
        im.resize((800,500),Image.LANCZOS).save(f'{R}/assets/thumbs/{s}.webp',quality=80,method=6)
    print(s)
