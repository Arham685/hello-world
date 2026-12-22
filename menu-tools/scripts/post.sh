#!/bin/bash
# Guna: post.sh NAMA   (dalam folder kerja; perlu NAMA_x4.png, hasil NAMA_x4f.png)
# Langkah: buang garisan gelap tepi -> warna keemasan -> buang hijau meja di tepi
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
python3 "$HERE/defringe.py" $1_x4.png $1_x4t.png 8
python3 "$HERE/grade.py" $1_x4t.png $1_x4g.png
python3 - $1 <<'PY'
import sys, numpy as np, cv2
from PIL import Image
n=sys.argv[1]
a=np.array(Image.open(n+'_x4g.png'))
al=a[...,3]
hsv=cv2.cvtColor(np.ascontiguousarray(a[...,:3]),cv2.COLOR_RGB2HSV)
h,s=hsv[...,0].astype(int),hsv[...,1].astype(int)
green=(h>=35)&(h<=105)&(s>22)&(al>0)
inner=cv2.erode((al>200).astype(np.uint8),np.ones((3,3),np.uint8),iterations=50)
band=(al>0)&(inner==0)
m=cv2.dilate((green&band).astype(np.uint8),np.ones((3,3),np.uint8),iterations=6).astype(bool)&band
al2=al.astype(np.float32); al2[m]=0
a[...,3]=np.minimum(cv2.GaussianBlur(al2,(0,0),1.6),al).astype(np.uint8)
Image.fromarray(a).save(n+'_x4f.png'); print(n,'ok',a.shape)
PY
