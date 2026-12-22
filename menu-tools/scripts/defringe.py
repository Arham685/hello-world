import cv2, numpy as np, sys
from PIL import Image
src,dst,k=sys.argv[1],sys.argv[2],int(sys.argv[3])
im=np.array(Image.open(src)); rgb=im[...,:3][...,::-1].copy(); a=im[...,3]
solid=(a>=250).astype(np.uint8)
band=((a>0)&(a<250)).astype(np.uint8)
band=cv2.dilate(band,np.ones((3,3),np.uint8),iterations=2)&(a>0)
# recolor edge band from interior colours
rgb2=cv2.inpaint(rgb,band*255,4,cv2.INPAINT_TELEA)
rgb=np.where(band[...,None]>0,rgb2,rgb)
# shrink alpha to drop dark rim, then soften
a2=cv2.erode(a,np.ones((3,3),np.uint8),iterations=k)
a2=cv2.GaussianBlur(a2,(0,0),1.0)
Image.fromarray(np.dstack([rgb[...,::-1],a2])).save(dst); print('ok')
