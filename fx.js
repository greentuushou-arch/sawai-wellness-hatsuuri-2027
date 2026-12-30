/* 控えめな花火：金と生成りの細い光が、ときどき上がって静かに消える */
(function(){
var still=matchMedia('(prefers-reduced-motion:reduce)').matches,COL=['#ffe3a0','#fff6e0','#f4b26a'];
document.querySelectorAll('canvas.fx').forEach(function(c){
  var x=c.getContext('2d'),W=0,H=0,D=1,B=[],on=false,next=0,last=0,k=0,raf=0;
  function size(){D=Math.min(devicePixelRatio||1,2);W=c.clientWidth;H=c.clientHeight;c.width=W*D;c.height=H*D;x.setTransform(D,0,0,D,0,0)}
  /* 文字に重ならないよう、PCは右側、スマホは左右の空きに上げる */
  function spot(){var wide=innerWidth>760,s=wide?[[.495,.22],[.93,.72],[.49,.55]]:[[.11,.46],[.89,.42],[.12,.56],[.9,.54]];return s[k++%s.length]}
  function make(age){var p=spot();return{x:p[0]*W,y:p[1]*H,r:(innerWidth>760?58:40)*(.85+Math.random()*.3),n:18,c:COL[k%3],t:age||0,s:Math.min(H*.42,190)}}
  function draw(b){
    var up=.7,life=2.3,t=b.t;x.lineCap='round';x.strokeStyle=x.fillStyle=b.c;
    if(t<up){var q=1-Math.pow(1-t/up,2),y=b.y+b.s*(1-q);x.globalAlpha=.7*(1-q*.5);x.lineWidth=2;x.beginPath();x.moveTo(b.x,y+16*(1-q)+4);x.lineTo(b.x,y);x.stroke();return true}
    var p=(t-up)/life;if(p>=1)return false;var e=1-Math.pow(1-p,3),fade=p<.45?1:1-(p-.45)/.55;
    [[1,b.n,0],[.55,b.n/2,.17]].forEach(function(g){for(var i=0;i<g[1];i++){var a=i/g[1]*6.2832+g[2],r=b.r*g[0]*e,l=b.r*.2*(1-p*.6),dy=p*p*16,cx=Math.cos(a),sy=Math.sin(a);
      x.globalAlpha=.85*fade;x.lineWidth=2;x.beginPath();x.moveTo(b.x+cx*Math.max(r-l,0),b.y+sy*Math.max(r-l,0)+dy);x.lineTo(b.x+cx*r,b.y+sy*r+dy);x.stroke();
      if(g[0]===1){x.beginPath();x.arc(b.x+cx*(r+6),b.y+sy*(r+6)+dy,1.8,0,7);x.fill()}}});
    return true}
  function tick(n){if(!on)return;var d=Math.min((n-last)/1000,.05);last=n;x.clearRect(0,0,W,H);
    if(n>next){B.push(make());next=n+1500+Math.random()*900}
    B=B.filter(function(b){b.t+=d;return draw(b)});x.globalAlpha=1;raf=requestAnimationFrame(tick)}
  function calm(){x.clearRect(0,0,W,H);k=0;draw(make(1.5));draw(make(1.7));x.globalAlpha=1}
  size();if(still)calm();
  var w0=innerWidth;addEventListener('resize',function(){if(innerWidth===w0)return;w0=innerWidth;size();if(still)calm()});
  if(still)return;
  new IntersectionObserver(function(e){var v=e[0].isIntersecting;if(v===on)return;on=v;if(v){size();last=performance.now();next=last+300;raf=requestAnimationFrame(tick)}else cancelAnimationFrame(raf)}).observe(c)
})})();
