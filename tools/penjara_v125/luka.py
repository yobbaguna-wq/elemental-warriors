import numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open('/mnt/user-data/uploads/8c212a6c-image.png').convert('L')).astype(np.float32)
a=np.clip((a-60)/130,0,1)
for h in range(6):
    c=a[h//3*512:h//3*512+512,h%3*512:h%3*512+512]
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15));m=cv2.GaussianBlur(cv2.dilate(c,k),(0,0),1.2);g=np.clip(cv2.GaussianBlur(cv2.dilate(c,k),(0,0),15)*1.3,0,1)
    o=np.zeros((512,1536,4),np.uint8);o[...,:3]=255
    for i,q in enumerate((c,m,g)):o[:,i*512:i*512+512,3]=np.uint8(q*255)
    Image.fromarray(o).save(f'luka_{h}.webp',quality=90,alpha_quality=95,method=6)
