import json,math
try: ANG=[math.degrees(math.atan2(-math.sin(math.radians(p[2]))/.643,math.cos(math.radians(p[2])))) for p in json.load(open('/home/claude/mundo_lp/pagina/dados.json'))['pontes']]
except Exception: ANG=[]
