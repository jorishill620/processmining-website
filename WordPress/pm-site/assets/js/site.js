/* processmining.nu — Raycast-style DRAFT behaviour. No dependencies. */
(function(){
'use strict';
var doc=document,reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
doc.documentElement.classList.add('js');
function $(s,c){return (c||doc).querySelector(s)}function $$(s,c){return [].slice.call((c||doc).querySelectorAll(s))}

/* ---------- reveal ---------- */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
$$('.rv').forEach(function(el){io.observe(el)});

/* ---------- shared pointer ---------- */
var P={x:.62,y:.35,tx:.62,ty:.35};
addEventListener('pointermove',function(e){P.tx=e.clientX/innerWidth;P.ty=e.clientY/innerHeight},{passive:true});

/* ---------- WebGL aurora: purple slabs of dithered light, parallaxed by the pointer ---------- */
var FS=[
  'precision mediump float;uniform vec2 r;uniform vec2 m;uniform float t;',
  'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}',
  'mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}',
  'vec3 layer(vec2 p,float depth,float freq,float ph,float w,vec3 col){',
  ' p=rot(-.62)*(p+m*depth);float x=p.x*freq+ph+t*.015*depth;float f=fract(x);',
  ' float face=smoothstep(0.,.04,f)*smoothstep(w,w-.5,f)*(1.-f/w);',
  ' float edge=smoothstep(.05,0.,abs(f-.0))*1.2+smoothstep(.03,0.,abs(f-w))*.5;',
  ' float cell=floor(x);float k=.55+.45*h(vec2(cell,depth));',
  ' return col*(face*.85+edge*.9)*k;}',
  'void main(){',
  ' vec2 uv=gl_FragCoord.xy/r;vec2 p=(uv-.5)*vec2(r.x/r.y,1.);',
  ' vec3 c=vec3(0.);',
  ' c+=layer(p,.10,1.7,.20,.62,vec3(.20,.05,.55))*.9;',
  ' c+=layer(p,.22,2.6,.55,.55,vec3(.45,.16,1.0));',
  ' c+=layer(p,.42,3.9,.10,.48,vec3(.72,.46,1.0))*.8;',
  ' c+=layer(p,.70,6.2,.80,.40,vec3(.90,.78,1.0))*.45;',
  ' float v=smoothstep(1.15,.15,length((uv-vec2(.5,.62))*vec2(1.1,1.5)));',
  ' c*=mix(.35,1.,1.-v*.8);',
  ' float top=smoothstep(1.,.55,uv.y);c*=mix(.55,1.,top);',
  ' float n=h(gl_FragCoord.xy+floor(t*8.));c+=(n-.5)*.11*(c.r+c.g+c.b+.2);',
  ' c=floor(c*14.+n)/14.;',
  ' gl_FragColor=vec4(c,1.);}'].join('\n');
function makeGL(cv){
  var gl=null;try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'})}catch(e){}
  if(!gl)return null;
  function sh(type,src){var s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return gl.getShaderParameter(s,gl.COMPILE_STATUS)?s:null}
  var v=sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'),f=sh(gl.FRAGMENT_SHADER,FS);if(!v||!f)return null;
  var p=gl.createProgram();gl.attachShader(p,v);gl.attachShader(p,f);gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))return null;
  gl.useProgram(p);
  var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  var a=gl.getAttribLocation(p,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
  var ur=gl.getUniformLocation(p,'r'),um=gl.getUniformLocation(p,'m'),ut=gl.getUniformLocation(p,'t');
  var scale=cv.hasAttribute('data-lo')?.4:.55;
  return {draw:function(now,mx,my){
    var w=Math.max(2,Math.round(cv.clientWidth*scale)),h=Math.max(2,Math.round(cv.clientHeight*scale));
    if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;gl.viewport(0,0,w,h)}
    gl.uniform2f(ur,cv.width,cv.height);gl.uniform2f(um,mx,my);gl.uniform1f(ut,now/1000);gl.drawArrays(gl.TRIANGLES,0,3)}};
}
/* sub-pages: add the aurora canvas to every .phero */
$$('.phero').forEach(function(h){var c=doc.createElement('canvas');c.className='phero__gl';c.setAttribute('data-gl','');c.setAttribute('data-lo','');c.setAttribute('aria-hidden','true');h.insertBefore(c,h.firstChild)});
var layers=[];
$$('canvas[data-gl]').forEach(function(cv){var g=makeGL(cv);if(!g)return;var L={cv:cv,g:g,vis:true};
  new IntersectionObserver(function(e){L.vis=e[0].isIntersecting}).observe(cv);layers.push(L)});
var t0=performance.now();
function draw(now){layers.forEach(function(L){if(L.vis)L.g.draw(now-t0,(P.x-.5)*.9,-(P.y-.5)*.6)})}

/* ---------- 3D window tilt + glare, spotlight on cards/keys/plans ---------- */
var win=$('#appwin');
var cm=$('.cta__mark');
function tilt(){
  if(cm){cm.style.setProperty('--lx',((P.x-.5)*30).toFixed(1)+'px');cm.style.setProperty('--ly',((P.y-.5)*20).toFixed(1)+'px')}
  if(!win)return;
  var rx=8+(P.y-.5)*-6,ry=(P.x-.5)*9;
  win.style.setProperty('--rx',rx.toFixed(2)+'deg');win.style.setProperty('--ry',ry.toFixed(2)+'deg');
  var r=win.getBoundingClientRect();
  win.style.setProperty('--mx',((P.x*innerWidth-r.left)/r.width*100).toFixed(1)+'%');
  win.style.setProperty('--my',((P.y*innerHeight-r.top)/r.height*100).toFixed(1)+'%');
}
function spot(sel,xv,yv){
  $$(sel).forEach(function(el){
    el.addEventListener('pointermove',function(e){var r=el.getBoundingClientRect();el.style.setProperty(xv,(e.clientX-r.left)+'px');el.style.setProperty(yv,(e.clientY-r.top)+'px')});
  });
}
spot('.fcard','--mx','--my');spot('.plan','--mx','--my');
$$('.key').forEach(function(k){var t=$('.key__top',k);k.addEventListener('pointermove',function(e){var r=k.getBoundingClientRect();t.style.setProperty('--kx',((e.clientX-r.left)/r.width*100)+'%');t.style.setProperty('--ky',((e.clientY-r.top)/r.height*100)+'%')})});

/* ---------- main loop (draws only visible canvases, pauses on hidden tabs) ---------- */
var raf;
function loop(now){
  P.x+=(P.tx-P.x)*.06;P.y+=(P.ty-P.y)*.06;
  if(!doc.hidden){draw(now);tilt()}
  raf=requestAnimationFrame(loop);
}
if(reduce){P.x=P.tx=.62;P.y=P.ty=.35;draw(4000);addEventListener('resize',function(){draw(4000)})}
else raf=requestAnimationFrame(loop);

/* ---------- keycaps: light up in sequence once visible ---------- */
var keys=$('#keys');
if(keys){
  new IntersectionObserver(function(es,o){if(es[0].isIntersecting){keys.classList.add('go');o.disconnect();
    if(!reduce){var ks=$$('.key',keys),i=0;setInterval(function(){ks.forEach(function(k){k.classList.remove('lit')});ks[i%ks.length].classList.add('lit');i++},1100)}}},{threshold:.3}).observe(keys);
}

/* ---------- launcher demo: types, filters, selects, opens, toasts ---------- */
var D=window.__PM||{items:[],q:[]};
var q=$('#q'),ph=$('#qph'),list=$('#plist'),det=$('#pdet'),toast=$('#toast'),kE=$('#kEnter');
var lis=list?$$('li',list):[];
var nodes=$$('.fn',det),edges=$$('.fe',det),dot=$('.fdot',det);
var bars=$$('.det__bars i',det);
function sleep(ms){return new Promise(function(r){setTimeout(r,ms)})}
var alive=true;
function setItem(i,animate){
  var it=D.items[i];if(!it)return;
  lis.forEach(function(l,k){l.classList.toggle('on',k===i)});
  det.classList.add('out');
  setTimeout(function(){
    var num=$('#dnum'),to=parseInt(it[1],10);
    $('#dlbl').textContent=it[2];$('#dnote').textContent=it[0];$('#dchip').textContent=it[3];
    nodes.forEach(function(n,k){n.classList.toggle('hot',k===it[4]||k===0||k===3)});
    edges.forEach(function(e){var c=e.getAttribute('data-e').split('-').map(Number);e.classList.toggle('hot',c[1]===it[4]||c[0]===it[4])});
    bars.forEach(function(b,k){b.style.setProperty('--h',(18+((k*37+i*23)%70))+'%')});
    det.classList.remove('out');
    if(reduce||!animate){num.textContent=to;return}
    var s=performance.now();(function tick(n){var p=Math.min(1,(n-s)/700);num.textContent=Math.round(to*(1-Math.pow(1-p,3)));if(p<1&&alive)requestAnimationFrame(tick)})(s);
  },animate?180:0);
}
function flowDot(){
  if(reduce||!dot)return;
  var path=edges.filter(function(e){return e.classList.contains('hot')})[0];if(!path)return;
  var len=path.getTotalLength(),s=performance.now();dot.style.opacity=1;
  (function mv(n){var p=Math.min(1,(n-s)/900),pt=path.getPointAtLength(len*p);dot.setAttribute('cx',pt.x);dot.setAttribute('cy',pt.y);if(p<1&&alive)requestAnimationFrame(mv);else dot.style.opacity=0})(s);
}
async function type(text){
  q.textContent='';ph.classList.add('off');
  for(var i=1;i<=text.length;i++){q.textContent=text.slice(0,i);await sleep(70+Math.random()*60)}
}
async function erase(){var s=q.textContent;while(s.length){s=s.slice(0,-1);q.textContent=s;await sleep(22)}ph.classList.remove('off')}
async function demo(){
  if(!q||!lis.length||!win)return;
  if(reduce){q.textContent=D.q[0];ph.classList.add('off');list.classList.add('in');setItem(0,false);return}
  // wait until visible
  await new Promise(function(r){var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){o.disconnect();r()}},{threshold:.35});o.observe(win)});
  list.classList.add('in');
  var i=0;
  while(alive){
    await sleep(700);
    await type(D.q[i%D.q.length]);
    await sleep(250);
    setItem(i%D.items.length,true);flowDot();
    await sleep(1700);
    kE.classList.add('press');await sleep(180);kE.classList.remove('press');
    toast.classList.add('show');await sleep(2100);toast.classList.remove('show');
    await sleep(400);await erase();i++;
  }
}
demo();

/* ---------- counters + live alerts feed ---------- */
(function(){
  var al=$('#alerts');if(!al)return;
  var items=$$('li',al),html=items.map(function(l){return l.outerHTML});
  if(reduce)return;
  var i=0;items.forEach(function(l){l.style.animation='none'});
  setInterval(function(){
    if(doc.hidden)return;
    var last=al.lastElementChild;al.insertBefore(last,al.firstChild);
    last.style.animation='none';void last.offsetWidth;last.style.animation='';
  },3200);
})();


/* ---------- navigation ---------- */
(function(){
  var nav=$('#nav'),b=$('#burger');if(!nav)return;
  function solid(){nav.classList.toggle('solid',scrollY>20)}solid();addEventListener('scroll',solid,{passive:true});
  if(b){b.addEventListener('click',function(){var o=nav.classList.toggle('open');b.setAttribute('aria-expanded',o)});
    $$('.nav__links a',nav).forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');b.setAttribute('aria-expanded','false')})})}
  var dd=$('.dd',nav),db=dd&&$('.dd__btn',dd);
  if(dd&&db){
    db.addEventListener('click',function(e){e.stopPropagation();var o=dd.classList.toggle('open');db.setAttribute('aria-expanded',o)});
    doc.addEventListener('click',function(){dd.classList.remove('open');db.setAttribute('aria-expanded','false')});
    doc.addEventListener('keydown',function(e){if(e.key==='Escape'){dd.classList.remove('open');db.setAttribute('aria-expanded','false');nav.classList.remove('open')}});
  }
})();

/* ---------- connector section helper: tooltips on keyboard focus handled in CSS ---------- */
})();
