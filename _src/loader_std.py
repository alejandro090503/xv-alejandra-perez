# -*- coding: utf-8 -*-
import pathlib
P=pathlib.Path('save-the-date/index.html');s=P.read_text(encoding='utf8')
assert 'id="ld"' not in s
css='''
/* LOADER: el nombre se llena de oro con la carga real; al terminar las flores se asientan y entra la página */
body::before{transform:scale(1.16);transition:transform 2.4s cubic-bezier(.16,.8,.24,1)}
body.listo::before{transform:none}
#ld{position:fixed;inset:0;z-index:50;display:flex;flex-direction:column;align-items:center;justify-content:center;transition:opacity .9s ease,visibility 0s .9s;animation:ldsalva 0s 9s forwards}
@keyframes ldsalva{to{opacity:0;visibility:hidden}}
.listo #ld{opacity:0;visibility:hidden}
#ld::before{content:"";position:absolute;inset:0;background:radial-gradient(70% 42% at 50% 50%,rgba(255,253,251,.97) 40%,rgba(255,253,251,.62) 75%,rgba(255,253,251,.35));z-index:-1}
#ldc{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.ldt{position:relative;font-style:italic;font-size:21px;color:#7a5b1f;opacity:0;animation:ldin 1s .1s ease forwards}
.ldn{position:relative;font-weight:600;font-size:clamp(58px,17vw,96px);line-height:1.2;letter-spacing:.02em;color:rgba(126,63,74,.17);opacity:0;animation:ldin 1.1s .25s ease forwards}
.ldn b{position:absolute;inset:0;font-weight:600;white-space:nowrap;clip-path:inset(0 calc(100% - var(--p,0%)) 0 0);
  background:linear-gradient(100deg,#7e3f4a 0%,#b76e79 26%,#c9992b 48%,#f0d58a 56%,#c9992b 64%,#b76e79 82%,#7e3f4a 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.ldl{position:relative;width:min(66vw,330px);height:1px;margin-top:10px;background:rgba(183,110,121,.28)}
.ldl i{position:absolute;left:0;top:0;height:1px;width:100%;transform-origin:0 50%;transform:scaleX(var(--k,0));background:linear-gradient(90deg,rgba(212,175,55,.2),#c9992b)}
.ldl u{position:absolute;left:var(--p,0%);top:0;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:radial-gradient(circle,#fffbe8 0 5%,rgba(236,200,106,.85) 11%,rgba(236,200,106,.28) 32%,rgba(236,200,106,0) 68%)}
@keyframes ldin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
main>*{opacity:0;transform:translateY(22px);transition:opacity 1.1s ease,transform 1.2s cubic-bezier(.2,.8,.2,1)}
.listo main>*{opacity:1;transform:none}
.listo main>:nth-child(1){transition-delay:.35s}.listo main>:nth-child(2){transition-delay:.55s}.listo main>:nth-child(3){transition-delay:.75s}.listo main>:nth-child(n+4){transition-delay:.9s}
@media(prefers-reduced-motion:reduce){body::before,main>*,#ld{transition-duration:.01s;transform:none}#ldc,.ldl u{display:none}}
'''
s=s.replace('</style>',css+'</style>\n<noscript><style>#ld{display:none}main>*{opacity:1;transform:none}</style></noscript>',1)
html='''<div id="ld" role="status" aria-label="Cargando">
  <canvas id="ldc"></canvas>
  <p class="ldt">Save the Date</p>
  <p class="ldn" aria-hidden="true">Alejandra<b>Alejandra</b></p>
  <div class="ldl"><i></i><u></u></div>
</div>
'''
s=s.replace('<body>\n','<body>\n'+html,1)
js='''<script>
(function(){
  var L=document.getElementById('ld'),B=document.body,q=matchMedia('(prefers-reduced-motion: reduce)').matches,
      t0=performance.now(),MIN=q?300:2600,MAX=5500,hechos=0,total=3,p=0,fin=false,ant=t0;
  function ok(){hechos++}
  function img(u){var i=new Image();i.onload=i.onerror=ok;i.src=u}
  img('/hero-flores.jpg?v=2');img('/save-the-date/poster.jpg');
  (document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(ok,ok);
  /* polvo de oro */
  var c=document.getElementById('ldc'),g=c.getContext('2d'),W,H,D=Math.min(2,devicePixelRatio||1),P=[];
  function size(){W=innerWidth;H=innerHeight;c.width=W*D;c.height=H*D;g.setTransform(D,0,0,D,0,0)}
  size();addEventListener('resize',size);
  if(!q)for(var i=0;i<46;i++)P.push({x:Math.random(),y:Math.random(),r:.6+Math.random()*1.7,v:.012+Math.random()*.03,f:Math.random()*6.3,s:.8+Math.random()*2,o:Math.random()<.5?'#c9992b':'#e2bd62'});
  function paso(t){
    if(!L)return;
    var dt=Math.min(.05,(t-ant)/1000);ant=t;var e=t-t0;
    var meta=e>MAX?1:Math.min(hechos/total,e/MIN);
    p+=(meta-p)*Math.min(1,dt*7);if(meta===1&&p>.992)p=1;
    L.style.setProperty('--p',(p*100).toFixed(2)+'%');L.style.setProperty('--k',p.toFixed(4));
    g.clearRect(0,0,W,H);
    P.forEach(function(o){o.y-=o.v*dt;if(o.y<-.02){o.y=1.02;o.x=Math.random()}var a=.5+.5*Math.sin(t/1000*o.s+o.f);g.globalAlpha=a*a*.85;g.fillStyle=o.o;g.beginPath();g.arc((o.x+Math.sin(t/2600+o.f)*.012)*W,o.y*H,o.r,0,6.3);g.fill()});
    if(p===1&&!fin){fin=true;setTimeout(function(){B.classList.add('listo');setTimeout(function(){L.remove();L=null},1100)},q?0:420)}
    if(L)requestAnimationFrame(paso);
  }
  requestAnimationFrame(paso);
})();
</script>
'''
s=s.replace('</body>',js+'</body>',1)
P.write_text(s,encoding='utf8');print('ok')
