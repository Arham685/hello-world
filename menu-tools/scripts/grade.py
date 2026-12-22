import numpy as np, sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
im=np.array(Image.open(src)).astype(np.float32)/255
rgb,a=im[...,:3],im[...,3:]
mx=rgb.max(-1,keepdims=True); mn=rgb.min(-1,keepdims=True)
sat=(mx-mn)/(mx+1e-6)
# vibrance: boost low/mid saturation more, food only (sat>0.12)
w=np.clip((sat-0.10)/0.15,0,1)
gray=rgb.mean(-1,keepdims=True)
amt=0.32*(1-sat)*w
rgb=gray+(rgb-gray)*(1+amt)
# warm golden tint on food
rgb=rgb+w*np.array([0.025,0.008,-0.02])
# contrast S-curve
rgb=np.clip(rgb,0,1)
rgb=rgb+0.18*(rgb-0.5)*(1-np.abs(2*rgb-1))
# slight lift brightness
rgb=np.clip(rgb*1.03,0,1)
Image.fromarray((np.concatenate([rgb,a],-1)*255).astype(np.uint8)).save(dst)
