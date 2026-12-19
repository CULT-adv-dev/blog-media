import glob,os,tema
R='/home/claude/blog-media/pagine/'
for d in sorted(os.listdir(R))+['../casi-studio/'+x for x in('acorn','arquati','baro','ghione','unipolsai')]:
    for f in glob.glob(R+d+'/*.txt'):
        if 'prima' in f: continue
        c=open(f).read()
        if '[vc_raw_html]' not in c: print('salto',d,os.path.basename(f)); continue
        h=tema.decode(c)
        if "id='hm'" not in h: print('altro formato',d,os.path.basename(f)); continue
        n=tema.patch(h); p=tema.encode(c,n); assert tema.decode(p)==n
        g='/tmp/tema/'+d.replace('../casi-studio/','caso-'); os.makedirs(g,exist_ok=True)
        open(g+'/page.txt','w').write(p); open(g+'/s.html','w').write(n); print('ok',d,os.path.basename(f),h.count('<dl'),h.count('<em'))
