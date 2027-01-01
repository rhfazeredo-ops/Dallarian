"""python3 folhacl.py <skin> <heroi> [clipes] [g] [n]: folha com todos os clipes"""
import sys,json,struct,ve,numpy as np
M='/home/claude/her6/modelos/'
def clipes(h): b=open(M+h+'.p3','rb').read(); n=struct.unpack('<I',b[4:8])[0]; return json.loads(b[8:8+n])['c']
if __name__=='__main__':
    sp,h=sys.argv[1:3]; C=clipes(h); cs=sys.argv[3].split(',') if len(sys.argv)>3 and sys.argv[3] else list(C); g=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else '45').split(',')]; n=int(sys.argv[5]) if len(sys.argv)>5 else 12; T=int(sys.argv[6]) if len(sys.argv)>6 else 170
    ve.folha({'a':M+sp+'.h3'},M+h+'.p3',[[dict(sp='a',cl=c,f=f,g=q,k=T*.41,ay=.84) for f in np.linspace(0,C[c][1]-(0 if C[c][3] else 1),n,endpoint=not C[c][3])] for c in cs for q in g],'/tmp/fc.png',T)
