from cad import *
def arc(cx,cy,rx,ry,a0,a1,n=24):
    a=np.radians(np.linspace(a0,a1,n));return np.c_[cx+rx*np.cos(a),cy+ry*np.sin(a)]
def seg(x,y,P):
    d=np.full(x.shape,1e9,np.float32)
    for a,b in zip(P[:-1],P[1:]):
        v=b-a;t=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1])/(v@v+1e-12),0,1);d=np.minimum(d,np.hypot(x-a[0]-t*v[0],y-a[1]-t*v[1]))
    return d
def ossis(x,y):   # hand-drawn rounded letters, 12 mm cap height
    S_=np.vstack([arc(0,3,3.6,3,25,270),arc(0,-3,3.6,3,90,-155)])
    L=[arc(-23,0,5,6,0,360,48),S_+[-10.5,0],S_+[1.5,0],np.array([[10.5,-6],[10.5,6]]),S_+[20,0]]
    return mn(*[seg(x,y,p) for p in L])-0.95
def make(BW,BH,tag):
    ix,iy=BW/2+2.6,BH/2+2.6; ox,oy=ix+2.4,iy+2.4
    ZT=17.5;PT=ZT+1.6;H=PT+23+2.2;SP=38.0
    usbx=-BW/2+19;exitx=BW/2-10;swy=12;chx=ix-16.5
    def outer(x,y,z):
        d=rr2(x,y,ox,oy,11)
        a=d+np.where(z>H/2,6.0,3.0);b=np.abs(z-H/2)-H/2+np.where(z>H/2,6.0,3.0)
        return np.hypot(U(a,0),U(b,0))+I(U(a,b),0)-np.where(z>H/2,6.0,3.0)
    inner=lambda x,y,z: np.where(z>H/2,slab(rr2(x,y,ix,iy,7.6),z,2.2,H-2.2,3.0),slab(rr2(x,y,ix,iy,7.6),z,2.2,H-2.2,0.8))
    seam=lambda x,y,z: mx(np.abs(z-SP)-0.3,-(rr2(x,y,ox,oy,11)+0.4))
    bx=ix-2.5;by=iy-2.5;top=iy-1.0;batx=-ix+26.4
    def base(x,y,z):
        d=mx(outer(x,y,z),-inner(x,y,z),z-SP)
        adds=[box(x,y,z,(sx*bx,sy*by,7.3),(2.6,2.6,5.4),0.8) for sx in (-1,1) for sy in (-1,1)]
        adds+=[box(x,y,z,(batx+21.8,top-31,4.5),(0.7,20,2.6),0.6),box(x,y,z,(batx,top-62.8,4.5),(14,0.7,2.6),0.6)]
        adds+=[box(x,y,z,(chx+sx*9.8,-iy+14,3.4),(0.7,13,1.5),0.4) for sx in (-1,1)]
        adds+=[box(x,y,z,(chx,-iy+29,3.4),(6,0.7,1.5),0.4),box(x,y,z,(exitx,iy,PT+10),(5.5,1.6,5.5),1.6)]
        d=mx(mn(d,*adds),outer(x,y,z))
        cuts=[box(x,y,z,(chx,-oy,4.9),(4.75,7,1.9),1.8),                    # USB-C
              box(x,y,z,(chx+7.2,-oy,4.9),(1.0,7,1.0),1.0),                 # charge LED
              box(x,y,z,(ox,swy,7.4),(6,6.75,4.5),0.3),                     # rocker, flips along the height axis
              box(x,y,z,(ox,swy,7.4),(1.0,8.2,5.6),1.0),                    # recess so it can't snag
              box(x,y,z,(usbx,oy,PT+13.5),(6,7,4.5),2.0),                   # ESP32 micro-USB
              mx(np.hypot(x-exitx,z-(PT+10))-2.9,iy-4-y),                   # sleeved cable exit
              box(x,y,z,(-ox,0,SP),(2.5,9,1.6),1.4),seam(x,y,z)]
        cuts+=[box(x,y,z,(sx*ix,0,SP-2),(0.8,8,0.9),0.5) for sx in (-1,1)]
        return mx(d,-mn(*cuts))
    def lid(x,y,z):
        d=mx(outer(x,y,z),-inner(x,y,z),SP-z)
        lip=mx(rr2(x,y,ix-0.3,iy-0.3,7.3),-rr2(x,y,ix-1.7,iy-1.7,6),np.abs(z-(SP-1.75))-2.25)
        bumps=[box(x,y,z,(sx*(ix-0.45),0,SP-2),(0.75,6,0.6),0.5) for sx in (-1,1)]
        posts=[mx(np.hypot(x-sx*(BW/2-2),y+BH/2-2)-1.75,PT+0.3-z,z-(H-1)) for sx in (-1,1)]
        d=mn(d,lip,*bumps,*posts)
        return mx(d,-mn(box(x,y,z,(usbx,oy,PT+13.5),(6,7,4.5),2.0),box(x,y,z,(-ox,0,SP),(2.5,9,1.6),1.4),seam(x,y,z),mx(ossis(x,y)-0.45*(z-H),H-0.8-z)))
    def tray(x,y,z):
        d=slab(rr2(x,y,ix-0.3,iy-0.3,7.3),z,12.7,14.3,0.5)
        d=mx(d,-box(x,y,z,(2,iy-7,13),(8,2.5,4),2))
        sx,sy=np.abs(x),np.abs(y)
        stand=mx(np.hypot(sx-(BW/2-2),sy-(BH/2-2))-2.5,14-z,z-ZT)
        fence=mx(rr2(x,y,BW/2+1.6,BH/2+1.6,1.5),-rr2(x,y,BW/2+0.3,BH/2+0.3,0.3),14-z,z-PT,(BW/2-7)-sx,(BH/2-7)-sy)
        return mx(mn(d,stand,fence),rr2(x,y,ix-0.3,iy-0.3,7.3))
    mesh(tag+'case_1_base',base,(-ox,-oy,0),(ox,oy,SP),0.35)
    mesh(tag+'case_2_lid',lid,(-ox,-oy,PT),(ox,oy,H),0.265)
    mesh(tag+'case_3_divider_tray',tray,(-ix,-iy,12),(ix,iy,PT),0.4)
    g=[np.arange(-ox-1,ox+1,0.5),np.arange(-oy-1,oy+1,0.5),np.arange(0,H,0.5)]
    X,Y,Z=np.meshgrid(*g,indexing='ij');b,l,t=[f(X,Y,Z)<-0.15 for f in (base,lid,tray)]
    pcb=box(X,Y,Z,(0,0,ZT+0.8),(BW/2,BH/2,0.8))<-0.15
    bat=box(X,Y,Z,(batx,top-31,7.3),(21,31,5.2))<-0.15
    chg=box(X,Y,Z,(chx,-iy+14.2,4.6),(9,14,2.3))<-0.15
    sw=box(X,Y,Z,(ix-8,swy,7.4),(8,7,4.4))<-0.15
    print(tag,2*ox,2*oy,H,{k:round(float(v.sum())*.125,1) for k,v in dict(pcb=(b|l|t)&pcb,batt=bat&(b|t),chg=chg&(b|t|bat),switch=sw&(b|t|bat|chg),parts=(b&t)|(b&l)).items()})
    return dict(bat=[batx,top-31,7.3,42,62,10],chg=[chx,-iy+14.2,4.6,18,28,4.5],sw=[ox,swy,7.4],H=H,PT=PT,exit=[exitx,oy,PT+10],ix=ix,iy=iy)
