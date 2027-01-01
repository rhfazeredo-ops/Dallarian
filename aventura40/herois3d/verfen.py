"""verfen.py skins [graus] [zoom] [saida] [altura do centro] [clipe:quadro] : folha grande do Fenric. clipe 'reto' = em pe como na arte"""
import sys,os,json,struct,ve
M='/home/claude/her6/modelos/'; R='/tmp/fen_reto.p3'
def reto():
    """pose da arte: pernas um pouco abertas, bracos caidos"""
    import leva,heroi,fenric; from anim import gr
    import anim_fenric as an; r=an.r
    def f(t):
        q=dict(an.P0); q.update(q=(0,0,-.03),qr=(0,0,0),t=(2,0,0),h=0,yw=0,fl=(.20,-.02,0),fr=(-.20,-.02,0),yl=(22,0),yr=(-22,0),hl=(.50,-.12,.98),hr=(-.50,-.12,.98),zl=(-.62,-.78,0),zr=(.62,-.78,0),pl=(.9,.5,0),pr=(-.9,.5,0),om=0); an.pose(q)
    L=an.a.clipe('reto',f,.5,1); leva.poses({'reto':(L,30,1)},an.a.os,R); rd=lambda b:(json.loads(b[8:8+struct.unpack('<I',b[4:8])[0]]),b[8+struct.unpack('<I',b[4:8])[0]:])
    h,d=rd(open(R,'rb').read()); k,_=rd(open(M+'fenric.p3','rb').read()); assert h['o']==k['o']; h['j'],h['pa']=k['j'],k['pa']; s=json.dumps(h,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); open(R,'wb').write(b'HER3'+struct.pack('<I',len(s))+s+d)
if __name__=='__main__':
    a=sys.argv+['']*6; ss=a[1].split(','); gs=[float(x) for x in (a[2] or '0,40,180').split(',')]; z=float(a[3] or 1); T=620; cl,f=(a[6] or 'parado:0').split(':')
    if cl=='reto' and (not os.path.exists(R) or os.path.getmtime(R)<max(os.path.getmtime(M+'fenric.p3'),os.path.getmtime(__file__))): reto()
    ay=.95 if z==1 else .5+float(a[5] or 1.5)*.43*z
    ve.folha({s:M+s+'.h3' for s in ss},R if cl=='reto' else M+'fenric.p3',[[dict(sp=s,cl=cl,f=float(f),g=g,el=6,k=T*.43*z,ay=ay) for g in gs] for s in ss] if len(ss)>1 else [[dict(sp=ss[0],cl=cl,f=float(f),g=g,el=6,k=T*.43*z,ay=ay) for g in gs]],a[4] or '/tmp/fenric_d.png',T)
