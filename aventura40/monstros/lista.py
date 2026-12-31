# cada folha f do jogo -> comando que a gera.  python3 lista.py -> imprime "nome|comando"
import re,glob
F=open('/home/claude/mobs5/fs.txt').read().split()
S='/home/claude/mobs5/src/'; fe=open(S+'fera.py').read(); ch=open(S+'chefes.py').read()+''.join(open(f).read() for f in glob.glob(S+'*.txt'))
BANDO='bandido bruto bandida arqueiro feiticeiro esqueleto cavaleiro cultista capitao rei espantalho kobold draconato rainha mumia lobisomem'.split()
R={}
for f in F:
    if f in BANDO: R[f]='B'
    elif f.startswith('ch_'): R[f]='chefes.py '+f[3:]
    elif re.search(r'\bdef %s\('%f,ch): R[f]='chefes.py %s mob'%f
    elif re.search(r'\b%s=lambda'%f.replace('_g',''),fe): R[f]='fera.py '+f.replace('_g','')
    else: R[f]='?'
if __name__=='__main__': [print(k+'|'+v) for k,v in R.items()]
