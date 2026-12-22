import cv2, numpy as np, sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
im=np.array(Image.open(src)); rgb=im[...,:3][...,::-1].copy(); a=im[...,3]
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel('m/EDSR_x2.pb'); sr.setModel('edsr',2)
up=sr.upsample(rgb).astype(np.float32)
a2=cv2.resize(a,(up.shape[1],up.shape[0]),interpolation=cv2.INTER_CUBIC)
blur=cv2.GaussianBlur(up,(0,0),2)
out=np.clip(cv2.addWeighted(up,1.3,blur,-0.3,0),0,255).astype(np.uint8)
Image.fromarray(np.dstack([out[...,::-1],a2])).save(dst); print('done')
