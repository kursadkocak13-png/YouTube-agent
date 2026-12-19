"""Karakter görselinden 68 yüz noktası çıkarır (yerel facexlib modelleri, SadTalker klasöründen).
Kullanım: /tmp/stenv/bin/python landmark.py <gorsel.png> <cikti.json>"""
import sys, os, json
import numpy as np
from PIL import Image
ST = os.environ.get('SADTALKER', '/tmp/tools/SadTalker')
sys.path.insert(0, ST); os.chdir(ST)
from src.face3d.extract_kp_videos_safe import KeypointExtractor
img = Image.open(sys.argv[1]).convert('RGB')
kp = KeypointExtractor(device='cpu').extract_keypoint(img)
kp = np.array(kp).reshape(-1, 2)
if kp.mean() == -1:
    sys.exit('yüz bulunamadı')
json.dump({'w': img.width, 'h': img.height, 'kp68': kp.tolist()}, open(sys.argv[2], 'w'))
print('ok', kp[48:68].mean(0))
