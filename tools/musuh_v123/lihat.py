import sys
from rakit import *
cw,ch=250,300
ks=sys.argv[1].split(',');T=np.zeros((len(ks)*ch,8*cw,4),np.float32);T[...,:3]=(104,128,112);T[...,3]=255
mode=sys.argv[2]
for r,k in enumerate(ks):
    F,adv,*_=buat(k);fs=[('walk',i) for i in range(0,12,2)]+[('idle',0),('idle',4)] if mode=='w' else [('atk2',i) for i in(0,3,4,5,6,8,9)]+[('hurt',1)]
    for n,(a,i) in enumerate(fs):
        im,ax,ay=F[a][i];X,Y=int(n*cw+cw*.52-ax),int((r+1)*ch-10-ay);xa,ya=max(0,X),max(0,Y);s=im[ya-Y:,xa-X:];t=T[ya:ya+s.shape[0],xa:xa+s.shape[1]];over(t,s[:t.shape[0],:t.shape[1]])
Image.fromarray(np.clip(T[...,:3],0,255).astype('uint8')).save(sys.argv[3])
