from cad import *
# head coords: X right, Y up, Z front
P=np.array([(0,-22,-92),(30,-22,-87),(52,-22,-75),(64,-22,-60),(72,-10,-40),(75,12,-24),(76,30,-6),(75,32,10),(72,24,24),(68,14,34)],float)
def crom(P):
    Q=np.vstack([P[1]*[-1,1,1],P,2*P[-1]-P[-2]]);out=[];idx=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3];t=np.linspace(0,1,200,endpoint=False)[:,None];idx.append(len(out)*200)
        out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3))
    return np.vstack(out+[P[-1:]]),idx
C,idx=crom(P)
S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];L=S[-1];SJ=S[idx[3]]
T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
N=np.cross([0,1,0],T);N/=np.linalg.norm(N,axis=1,keepdims=True)
N*=np.where((N*(C-[0,0,-10])).sum(1)<0,-1,1)[:,None]   # N = away from head
B=np.cross(T,N);B*=np.sign(B[:,1:2]+1e-9)
tree=cKDTree(C)
def local(x,y,z):
    p=np.stack([x,y,z],-1);d,i=tree.query(p,distance_upper_bound=20,workers=-1)
    far=i>=len(C);i=np.where(far,0,i);q=p-C[i]
    s=S[i]+(q*T[i]).sum(-1);n=(q*N[i]).sum(-1);b=(q*B[i]).sum(-1)
    return s,np.where(far,30,n),b
def wave(s): return np.where(s<34,3*np.sin(2*np.pi*s/27)*np.clip((34-s)/10,0,1)*np.clip(s/6,0,1),0)
def sec(n,b,hn,hb,r): return rr2(n,b,hn,hb,r)
def bore(n,b): return np.hypot(n+1.1,b)-2.05      # closed tunnel for 2 wires
def spring(n,b,w): return np.hypot(n-2.25,b+w)-0.9
TG=12
def tongue(s,n,b):
    t=mx(sec(n,b,3.6,3.4,2.4),SJ-1-s,s-(SJ+TG))
    return mn(t,box(s,n,b,(SJ+8,0,3.35),(1.6,1.4,0.55),0.4))
HZ=-87.25   # inner face at rear centre
def hatchrec(x,y,z):
    return mn(box(x,y,z,(0,-22,HZ),(6.5,3.2,1.2),0.8),box(x,y,z,(0,-22,HZ-1.8),(5.0,2.2,1.4),0.6),box(x,y,z,(0,-22,HZ-1.9),(5.3,0.7,0.3),0.2))
def band(x,y,z):
    s,n,b=local(np.abs(x),y,z);w=wave(s);bb=b-w
    body=mn(mx(sec(n,bb,4.75,5.25,3.8),s-SJ),mx(tongue(s,n,b),-bore(n,bb),-spring(n,bb,w)))
    body=mn(body,box(x,y,z,(0,-28,-90.8),(5,6.2,3.4),3.0))
    junction=box(x,y,z,(0,-22.4,-90.9),(4.6,2.4,2.0),1.0)
    exit_=mx(np.hypot(x,z+91)-2.7,y+23,-40-y)
    return mx(body,-mn(mx(bore(n,bb),-s-1),spring(n,bb,w),junction,exit_,hatchrec(x,y,z)))
def hatch(x,y,z):   # snaps in from the inner face
    return mn(box(x,y,z,(0,-22,HZ-0.6),(6.35,3.05,0.6),0.5),box(x,y,z,(0,-22,HZ-1.9),(4.85,2.05,0.9),0.4),box(x,y,z,(0,-22,HZ-1.9),(5.15,0.6,0.22),0.2))
def arm_body(s,n,b):
    body=mx(sec(n,b,4.75,5.25,3.8),SJ-s,s-L)
    sock=mx(sec(n,b,3.8,3.6,2.5),s-(SJ+TG+0.4))
    snap=box(s,n,b,(SJ+8,0,3.55),(1.9,1.6,0.65),0.3)      # blind, no hole on the outside
    return mx(body,-mn(sock,snap,mx(spring(n,b,0),s-(L-16))))
# pod frame at arm end
E0=C[-1];u=np.array([-1.,0,0]);t=T[-1].copy();t[0]=0;t/=np.linalg.norm(t);v=np.cross(u,t)
def pod(x,y,z):
    q=np.stack([x,y,z],-1)-E0
    return q@u,q@t,q@v
def plate_solid(a,p,q): return slab(rr2(p,q,15,11.4,8.5),a,-4.75,3.6,2.8)
def recess(a,p,q):
    r=mx(rr2(p,q,13.25,9.55,6.3),-a)
    return mn(r,mx(rr2(p,q,13.7,10.0,6.7),np.abs(a-1.2)-0.45))
def wiring(a,p,q): return box(a,p,q,(-1.2,-3.5,0),(1.5,6.5,2.3),0.8)   # hidden space behind the transducer
def arm(x,y,z):
    s,n,b=local(x,y,z);a,p,q=pod(x,y,z)
    body=mn(arm_body(s,n,b),plate_solid(a,p,q))
    return mx(body,-mn(mx(bore(n,b),SJ-1-s,s-L),recess(a,p,q),wiring(a,p,q)))
def cup(x,y,z):
    a,p,q=pod(x,y,z)
    o=rr2(p,q,13.0,9.3,6.0)
    body=mn(U(slab(o,a,0,8.95),slab(o,a,-3,8.95,1.8)),mx(rr2(p,q,13.4,9.7,6.4),np.abs(a-1.2)-0.3))
    groove=mx(np.abs(a-5.6)-0.4,-rr2(p,q,12.6,8.9,5.6))
    pocket=box(a,p,q,(4.09,0,0),(4.11,11.1,7.35),0.4)
    return mx(body,-mn(pocket,groove))
def pad(x,y,z):   # soft crowned cap that snaps over the cup
    a,p,q=pod(x,y,z)
    top=10.15+1.0*np.clip(1-(p/13)**2-(q/9.3)**2,0,1)
    body=slab_top(rr2(p,q,14.3,10.6,7.3),a,3.75,top,1.4)
    cav=mx(rr2(p,q,13.15,9.45,6.15),a-9.0,3-a)
    bead=mx(rr2(p,q,13.3,9.6,6.3),-rr2(p,q,12.8,9.1,5.8),np.abs(a-5.6)-0.3)
    return mn(mx(body,-cav),bead)
def slab_top(d2,a,a0,a1,f):
    u=d2+f;v=U(a-a1,a0-a)+f
    return np.hypot(U(u,0),U(v,0))+I(U(u,v),0)-f
def bounds(mask):
    c=C[mask];return c.min(0)-9,c.max(0)+9
def build():
    lo,hi=bounds(S<=SJ+TG+2);lo[0]=-hi[0];lo[1]-=10;lo[2]-=6
    mesh('headset_1_neckband_TPU95A',band,lo,hi,0.32)
    lo,hi=bounds(S>=SJ-2);lo-=8;hi+=8
    mesh('headset_2_arm_right_TPU95A',arm,lo,hi,0.32)
    mesh('headset_3_arm_left_TPU95A',lambda x,y,z:arm(-x,y,z),[-hi[0],lo[1],lo[2]],[-lo[0],hi[1],hi[2]],0.32)
    for nm,f,res,i in (('headset_4_cup',cup,0.25,4),('headset_6_softpad',pad,0.25,6)):
        mesh(nm+'_right_TPU',f,E0-19,E0+19,res)
        mesh(nm+'_left_TPU',lambda x,y,z:f(-x,y,z),E0*[-1,1,1]-19,E0*[-1,1,1]+19,res)
    mesh('headset_7_rear_hatch_TPU95A',hatch,(-8,-27,-93),(8,-17,-86),0.2)
    print('arm',round(L-SJ),'pod gap',round(2*(E0[0]-11.15)))
