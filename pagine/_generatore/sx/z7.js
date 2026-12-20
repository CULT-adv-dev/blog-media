(function(){var S=SX,g=S.g,w=S.w,D=S.D,N=S.N,E=S.E;S.lega(function(){var l=g('l'),t=Math.min(100,g('t'))/100,c=Math.min(100,g('c'))/100,k=Math.min(100,g('k'))/100,n=l*t*c*k,r=n*g('v');
w('big',N(r)+E);w('n',D(n,1));w('a',N(r*12)+E);w('s',N(l*t*k*g('p'))+E);w('z',D(n/2,1));
w('msg',!(l*t>0)?'Nessun ritardo, nessuna vendita persa. Continua cos\u00ec.':'Su '+N(l)+' contatti, '+N(l*t)+' aspettano pi\u00f9 di un\u2019ora. Oggi chiudi circa '+D(l*c-n,1)+' clienti, potresti arrivare a '+D(l*c,1)+'.')})})();
