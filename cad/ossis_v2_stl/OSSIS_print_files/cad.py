import numpy as np, sys, json, base64
from scipy.spatial import cKDTree
from scipy.ndimage import label, distance_transform_edt as edt
from skimage.measure import marching_cubes
import scipy.sparse as sp
from PIL import Image, ImageDraw, ImageFont
OUT='/mnt/user-data/outputs/OSSIS_print_files/'
U=np.maximum; I=np.minimum
def mn(*a): return np.minimum.reduce(a)
def mx(*a): return np.maximum.reduce(a)
def box(x,y,z,c,h,r=0.0):
    q=[np.abs(v-ci)-hi+r for v,ci,hi in zip((x,y,z),c,h)]
    return np.sqrt(sum(U(a,0)**2 for a in q))+I(mx(*q),0)-r
def rr2(x,y,hx,hy,r):
    a=np.abs(x)-hx+r;b=np.abs(y)-hy+r
    return np.hypot(U(a,0),U(b,0))+I(U(a,b),0)-r
def slab(d2,z,z0,z1,f=0.0):
    a=d2+f;b=np.abs(z-(z0+z1)/2)-(z1-z0)/2+f
    return np.hypot(U(a,0),U(b,0))+I(U(a,b),0)-f
VIEW={}
def taubin(v,f,it):
    e=np.unique(np.sort(f[:,[0,1,1,2,2,0]].reshape(-1,2),1),axis=0);n=len(v)
    A=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr();A=A+A.T
    A=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A;v=v.astype(float)
    for i in range(2*it): v=v+(0.5 if i%2==0 else -0.52)*(A@v-v)
    return v
def viewmesh(f,v,fc,cell,lid=False):
    key=np.floor(v/cell).astype(int)
    if lid:
        fine=(np.abs(v[:,0])<34)&(np.abs(v[:,1])<10)&(v[:,2]>v[:,2].max()-1.6)
        key[fine]=np.floor(v[fine]/0.2).astype(int)+100000
    _,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();c=np.bincount(inv)
    u=np.stack([np.bincount(inv,v[:,i])/c for i in range(3)],1);t=inv[fc]
    t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    g=np.zeros_like(u)
    for i in range(3):
        d=np.zeros(3);d[i]=0.12
        for k in range(0,len(u),40000):
            p=u[k:k+40000];g[k:k+40000,i]=f(*(p+d).T)-f(*(p-d).T)
    g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9
    return u,t,g
def mesh(name,f,lo,hi,res=0.35):
    lo=np.array(lo,float)-1;hi=np.array(hi,float)+1
    ax=[np.arange(lo[i],hi[i]+res,res,dtype=np.float32) for i in range(3)]
    vol=np.empty([len(a) for a in ax],np.float32)
    for i in range(0,len(ax[0]),24):
        X,Y,Z=np.meshgrid(ax[0][i:i+24],ax[1],ax[2],indexing='ij'); vol[i:i+24]=f(X,Y,Z)
    for s in (0,-1): vol[s]=U(vol[s],1);vol[:,s]=U(vol[:,s],1);vol[:,:,s]=U(vol[:,:,s],1)
    l,n=label(vol<0)
    if n>1:
        k=np.bincount(l.ravel());k[0]=0;bad=(l>0)&(l!=k.argmax());print(name,'removed stray voxels',int(bad.sum()));vol[bad]=0.05;n=label(vol<0)[1]
    v,fc,_,_=marching_cubes(vol,0,spacing=(res,)*3); v+=lo
    fc=fc[:,::-1]
    T=v[fc]
    if np.einsum('ij,ij->i',T[:,0],np.cross(T[:,1],T[:,2])).sum()<0: fc=fc[:,::-1]
    v=taubin(v,fc,8); T=v[fc]
    e=np.sort(fc[:,[0,1,1,2,2,0]].reshape(-1,2),1); _,c=np.unique(e,axis=0,return_counts=True)
    rec=np.zeros(len(T),dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]);rec['v']=T
    nr=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);rec['n']=nr/(np.linalg.norm(nr,axis=1,keepdims=True)+1e-12)
    open(OUT+name+'.stl','wb').write(b'\0'*80+np.uint32(len(T)).tobytes()+rec.tobytes())
    print(name,'bodies',n,'bad_edges',int((c!=2).sum()),'size',np.round(np.ptp(v,axis=0),1),'tri',len(T))
    VIEW[name]=viewmesh(f,v,fc,0.6 if 'case' in name else 0.45,'lid' in name)
