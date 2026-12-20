"""Crea UNA cover del blog. Esempio:
python3 nuova.py --cat ST --titolo "Agenzia marketing/*digitale" --sotto "Come funziona la collaborazione nei primi 90 giorni." --motivo calen --icona users --chip1 "Primi 90 giorni" --chip2 "Ruoli chiari" --out /tmp/nome-file.jpg"""
import argparse,json,os,subprocess,sys,tempfile,shutil
a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
for k in('cat','titolo','sotto','motivo','icona','chip1','chip2','out'): a.add_argument('--'+k,required=True)
v=a.parse_args();os.chdir(os.path.dirname(os.path.abspath(__file__)))
from lib import M
from cover import IC
CAT='ST NO DA VE AD TO AI LG PS BR SO CS CU CO SEO'.split()
if v.cat not in CAT: sys.exit('categoria non valida: '+', '.join(CAT))
if v.motivo not in M: sys.exit('motivo non valido: '+', '.join(M))
if v.icona not in IC and (len(v.icona)>8 or (v.icona.isalpha() and v.icona.islower())): sys.exit('icona non valida (o sigla fino a 8 caratteri): '+', '.join(IC))
t=[v.titolo,v.sotto,v.chip1,v.chip2]
if any('|' in x for x in t): sys.exit('il carattere | non si può usare')
d=tempfile.mkdtemp();json.dump([{'id':1,'slug':'_'}],open(d+'/p.json','w'))
open(d+'/d.txt','w').write('|'.join(['1',v.cat,v.titolo,v.sotto,v.motivo,v.icona,v.chip1,v.chip2])+'\n')
subprocess.run([sys.executable,'tutte.py','1'],check=True,env={**os.environ,'POSTS':d+'/p.json','DATI':d+'/d.txt'})
shutil.move('out/1.jpg',v.out);print('creata',v.out)
