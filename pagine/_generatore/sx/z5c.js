(function(){var S=SX,G=S.G,T=G('sxTela'),X=T.getContext('2d'),s=0,f=0,im=null,nome='immagine',tipo='image/jpeg',
geo=function(){var F=SOC[s][1][f],W=F[1],H=F[2],z=Math.max(W/im.width,H/im.height)*G('sxZoom').value/100,w=im.width*z,h=im.height*z;return{W:W,H:H,w:w,h:h,x:(W-w)*G('sxX').value/100,y:(H-h)*G('sxY').value/100,z:z}},
dis=function(){var F=SOC[s][1][f],W=F[1],H=F[2],a;T.width=W;T.height=H;X.fillStyle='#fff';X.fillRect(0,0,W,H);
if(im){a=geo();X.imageSmoothingQuality='high';X.drawImage(im,a.x,a.y,a.w,a.h)}else{X.fillStyle='#e6f5ec';X.fillRect(0,0,W,H);X.strokeStyle='#8ec641';X.lineWidth=Math.max(3,W/270);X.beginPath();X.moveTo(0,0);X.lineTo(W,H);X.moveTo(W,0);X.lineTo(0,H);X.stroke()}
G('sxCor').style.width=Math.round(Math.min(560,520*W/H))+'px';
var d=G('sxDet'),x=F[3];if(im&&a.z>1.02)x+=' Attenzione: la tua immagine \u00e8 pi\u00f9 piccola del formato e pu\u00f2 risultare sgranata.';d.textContent=x;
var m=function(p,q){return q?m(q,p%q):p},k=m(W,H),R=W===1080&&H===1350?'4:5':k>=40?(W/k)+':'+(H/k):S.D(W/H,2)+':1';G('sxMis').textContent=W+' \u00d7 '+H+' pixel';G('sxRap').textContent='formato '+R;
var c=G('sxCor');c.querySelectorAll('.hm-sxz').forEach(function(z){z.remove()});if(H===1920&&W===1080)[['top','14%'],['bottom','20%']].forEach(function(v){var z=S.d.createElement('i');z.className='hm-sxz';z.style[v[0]]=0;z.style.height=v[1];c.appendChild(z)});
G('sxScar').disabled=!im},
form=function(){var b=G('sxFor');b.textContent='';SOC[s][1].forEach(function(x,n){var e=S.d.createElement('button');e.type='button';e.dataset.v=n;e.textContent=x[0];b.appendChild(e)});S.sel('sxFor',b.children[f])};
S.scelta('sxSoc',function(v){s=+v;f=0;form();dis()});S.scelta('sxFor',function(v){f=+v;dis()});
G('sxFile').addEventListener('change',function(e){var F=e.target.files[0];if(!F)return;var u=URL.createObjectURL(F),i=new Image();i.onload=function(){im=i;nome=F.name.replace(/\.[^.]*$/,'').replace(/[^\w\-]+/g,'-').slice(0,50)||'immagine';tipo=F.type==='image/png'?'image/png':'image/jpeg';G('sxZoom').value=100;G('sxX').value=50;G('sxY').value=50;G('sxReg').classList.remove('hm-hidden');S.sl();dis()};i.onerror=function(){URL.revokeObjectURL(u);G('sxDet').textContent='Questo file non si apre. Prova con un JPG o un PNG.'};i.src=u});
var P=null;T.addEventListener('pointerdown',function(e){if(im){P=[e.clientX,e.clientY,+G('sxX').value,+G('sxY').value];T.setPointerCapture(e.pointerId)}});
T.addEventListener('pointermove',function(e){if(!P||!im)return;var a=geo(),r=T.width/T.getBoundingClientRect().width,k=function(q,v,A,B){return Math.abs(A-B)<1?v:Math.min(100,Math.max(0,v+q*r/(A-B)*100))};G('sxX').value=k(e.clientX-P[0],P[2],a.W,a.w);G('sxY').value=k(e.clientY-P[1],P[3],a.H,a.h);S.sl();dis()});
['pointerup','pointercancel'].forEach(function(n){T.addEventListener(n,function(){P=null})});
G('sxScar').addEventListener('click',function(){if(!im)return;T.toBlob(function(b){var u=URL.createObjectURL(b);S.scarica(u,nome+'-'+T.width+'x'+T.height+(tipo==='image/png'?'.png':'.jpg'));setTimeout(function(){URL.revokeObjectURL(u)},4000)},tipo,.92)});
form();S.lega(dis)})();
