import numpy as np,pickle
from PIL import Image
from scipy import ndimage as nd
U='/mnt/user-data/uploads/'
A=dict(skel=('889450cc','4cf25897','g','7c6e2a98'),elit=('466b6e57','916ea429','b','b016482f'),zomb=('054a81c9','b208a847','m','f0f52e67'),monk=('92904714','4598075e','g','2f5c4fdd'),dog=('9f7a6e42','81526294','g','e190928a'),mage=('f0ad8bb2','6141f7a5','g','da1e9b2d'),arch=('4b3343d9','600fb109','g','4b9361c4'),gen=('38b40e09','d45a7717','g','12e41deb'))
def kunci(f,c):
    a=np.asarray(Image.open(U+f+'-image.png').convert('RGB')).astype(np.float32).copy();r,g,b=a[...,0].copy(),a[...,1].copy(),a[...,2].copy()
    d={'g':g-np.maximum(r,b),'b':b-np.maximum(r,g),'m':np.minimum(r,b)-g}[c];lo,hi=dict(g=(45,150),b=(80,190),m=(55,170))[c]
    k=np.clip((d-lo)/(hi-lo),0,1);inti=nd.binary_dilation(k>.9,iterations=4);k=np.where(inti,k,0);al=1-k
    t=nd.binary_dilation(k>.05,iterations=3)
    if c=='g':a[...,1]=np.where(t,np.minimum(g,np.maximum(r,b)),g)
    if c=='b':a[...,2]=np.where(t,np.minimum(b,np.maximum(r,g)),b)
    if c=='m':
        e=np.where(t,np.maximum(0,np.minimum(r,b)-g-4),0);a[...,0]=r-e;a[...,2]=b-e
    return np.dstack([a*al[...,None],al*255]).astype(np.float32)
def grup(a,n,nm):
    for it in(3,2,1,0):
        q=a[...,3]>40;l,k=nd.label(nd.binary_dilation(q,iterations=it) if it else q);z=nd.sum(q,l,range(1,k+1));besar=[i for i in range(k) if z[i]>700]
        if len(besar)>=n:break
    bb=[];cm=nd.center_of_mass(q,l,range(1,k+1));R=2 if n==4 else 3;CN=2 if n==4 else 4
    sel={}
    for i in besar:
        cell=(min(R-1,int(cm[i][0]/(1254/R))),min(CN-1,int(cm[i][1]/(1254/CN))));sel.setdefault(cell,[]).append(i)
    o=[]
    for cell in sorted(sel):
        m=np.isin(l,[i+1 for i in sel[cell]]);y=np.where(m.any(1))[0];x=np.where(m.any(0))[0];o.append(((int(x[0]),int(y[0]),int(x[-1])+1,int(y[-1])+1),(a*m[...,None])[y[0]:y[-1]+1,x[0]:x[-1]+1]))
    print(nm,len(o),[len(v) for v in sel.values()],[q[0] for q in o]);return o
if __name__=='__main__':
    P={}
    for k,(s,p,c,d) in A.items():
        P[k]=dict(pose=grup(kunci(s,c),4,k),kep=grup(kunci(p,c),12,k));ds=kunci(d,c);P[k]['desain']=ds
    pickle.dump(P,open('p.pkl','wb'))
