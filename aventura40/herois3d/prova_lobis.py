"""python3 prova_lobis.py skins|perto <sk>|mov <clipe:f,f,..> ..."""
import sys; sys.path.insert(0,'/home/claude/her6'); import fera
SK=['flb0','flbw','flbu','flbe','flbp','flbx','flbh']; m=sys.argv[1]
if m=='perto':
    k=sys.argv[2]; fera.folha([k],'f_lobis',[[dict(sp=k,cl='parado',f=0,g=g,el=10,k=185,ay=.93) for g in(0,45,90)],[dict(sp=k,cl='parado',f=0,g=g,el=e,k=185,ay=.9) for g,e in((180,10),(45,40),(0,40))]],sys.argv[3] if len(sys.argv)>3 else '/tmp/lobis_perto.png',560)
elif m=='skins': fera.folha(SK,'f_lobis',[[dict(sp=k,cl='parado',f=0,g=g,k=112,ay=.80) for k in SK] for g in(0,45,90,180)],'/tmp/lobis_skins.png',330)
elif m=='zoom': fera.folha(SK,'f_lobis',[[dict(sp=k,cl='parado',f=0,g=g,el=e,k=255,ay=ay) for k in sys.argv[2].split(',')] for g,e,ay in((-25,18,1.28),(40,40,.95))],'/tmp/lobis_zoom.png',620)
else:
    k=sys.argv[2]; L=[]
    for a in sys.argv[4:]: c,f,g=(a.split(':')+['45'])[:3]; L.append([dict(sp=k,cl=c,f=int(x),g=int(g),k=78,ay=.74) for x in f.split(',')])
    fera.folha([k],'f_lobis',L,sys.argv[3],280)
