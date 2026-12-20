(function(){var S=SX,g=S.g,w=S.w,D=S.D,N=S.N,E=S.E;S.lega(function(){var s=g('s'),r=g('r'),m=Math.min(100,g('m'))/100,c=g('c'),ok=s>0,o=ok?r/s:0,p=ok&&m>0?(s+c)/(m*s):0,u=r*m-s-c,q=p?o/p:0;
w('big',ok?D(o,2):'\u2013');w('p',p?D(p,2):'\u2013');w('g',N(u)+E);w('x',N(Math.max(0,r*m-c))+E);w('i',r>0?D(s/r*100,1)+'%':'\u2013');
S.G('sxPos').style.left=(q?Math.min(97,Math.max(3,50*q)):3)+'%';
w('msg',!ok?'Scrivi quanto hai speso in pubblicit\u00e0.':!(m>0)?'Scrivi il tuo margine.':Math.abs(u)<1?'Sei in pareggio: non guadagni e non perdi.':u>0?'Sopra il pareggio: la campagna ti lascia '+N(u)+E+'.':'Sotto il pareggio: con questo margine perdi '+N(-u)+E+'.')})})();
