import sys, time, numpy as np, torch, cv2
from PIL import Image
from spandrel import ModelLoader
torch.set_num_threads(4)
src,dst=sys.argv[1],sys.argv[2]
m=ModelLoader().load_from_file((sys.argv[3] if len(sys.argv)>3 else 'RealESRGAN_x4plus.pth')).model.eval()
im=np.array(Image.open(src).convert('RGBA'))
rgb=im[...,:3].astype(np.float32)/255; a=im[...,3]
H,W=rgb.shape[:2]; T=256; P=16; S=4
out=np.zeros((H*S,W*S,3),np.float32)
t=time.time()
with torch.no_grad():
  for y in range(0,H,T):
    for x in range(0,W,T):
      y0,x0=max(y-P,0),max(x-P,0); y1,x1=min(y+T+P,H),min(x+T+P,W)
      t_in=torch.from_numpy(rgb[y0:y1,x0:x1].transpose(2,0,1)).unsqueeze(0)
      o=m(t_in)[0].numpy().transpose(1,2,0)
      oy,ox=(y-y0)*S,(x-x0)*S; hh=min(T,H-y)*S; ww=min(T,W-x)*S
      out[y*S:y*S+hh,x*S:x*S+ww]=o[oy:oy+hh,ox:ox+ww]
    print(y,round(time.time()-t),flush=True)
out=(out.clip(0,1)*255).astype(np.uint8)
a2=cv2.resize(a,(W*S,H*S),interpolation=cv2.INTER_CUBIC)
Image.fromarray(np.dstack([out,a2])).save(dst); print('done',out.shape,flush=True)
