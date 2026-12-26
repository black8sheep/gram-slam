/* The result card: a hospital at night, one floor per stage from the mouth down to the TB effusion.
   One Shot lights the floors you reached. Full Code lights each floor's windows by how much of it was cleared */
(function (root) {
const W=1080,H=1350,TAU=Math.PI*2,PAPER='#fdeeee',GOLD='#ffd98a',INKS={one:{INK:'#2b2560',M:'#7a70cc',D:'#463b9b',L:'#c9c3f0',P:'#ece8fb',HOT:'#e2507d',name:'#ffb3c8',soft:'#bdb8ec'},full:{INK:'#5e1238',M:'#ec6890',D:'#bd2c5f',L:'#f9c0d0',P:'#fde3ea',HOT:'#6a5fc4',name:'#ffffff',soft:'#f3b3c8'}};
const F1=(n,q)=>`${n} ${q}px "Pixelify Sans"`,F2=(n,q)=>`${n} ${q}px "Atkinson Hyperlegible"`,NAMES=['Mouth','Pharynx','Larynx','Trachea','Bronchi','Bronchioles','Alveoli','TB effusion'];
/* how many of a floor's windows are lit. The share link carries these numbers, and the site draws the same card from them */
const FH=592/7,lit=(v,n)=>v>=1?n:v>0?Math.max(1,Math.min(n-1,Math.round(v*n))):0;
function draw(o){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),K=INKS[o.full?'full':'one'],{INK,M,D,L,P,HOT}=K,f=o.f,hot=i=>!o.full&&i===o.at-1,on=i=>f[i]>0;
 const rr=(X,Y,w,h,r,col)=>{x.fillStyle=col;x.beginPath();x.roundRect(X,Y,w,h,r);x.fill()},ci=(X,Y,r,col)=>{x.fillStyle=col;x.beginPath();x.arc(X,Y,r,0,TAU);x.fill()},ln=(a,w,col)=>{x.strokeStyle=col;x.lineWidth=w;x.lineCap=x.lineJoin='round';x.beginPath();a.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke()};
 const dots=(clip,col,g,size,y0=0,y1=1010)=>{x.save();if(clip)x.clip(clip);x.fillStyle=col;for(let j=0;j*g*.9<y1-y0;j++)for(let i=0;i*g<W+g;i++){const X=i*g+(j%2)*g/2,Y=y0+j*g*.9,s=Math.min(g*.6,size(X,Y));if(s>.5){x.beginPath();x.arc(X,Y,s,0,TAU);x.fill()}}x.restore()};
 const text=(s,Y,ft,col,max,e,X=W/2,al='center')=>{x.textAlign=al;let q=+ft.match(/ (\d+)px/)[1];x.font=ft;while(x.measureText(s).width>max&&q>20){q-=2;x.font=ft.replace(/ \d+px/,` ${q}px`)}if(e){x.fillStyle=e;for(const[a,b]of[[-6,0],[6,0],[0,-6],[0,6]])x.fillText(s,X+a,Y+b)}x.fillStyle=col;x.fillText(s,X,Y)};
 const dark=true;x.fillStyle=dark?INK:PAPER;x.fillRect(0,0,W,H);if(!dark)dots(null,'#f7a9bb',13,(X,Y)=>6.4*Math.max(0,Math.hypot(X-540,(Y-590)*1.02)/780-.5));
 { /* a hospital at night, one floor per stage: Mouth on top, TB effusion at the bottom. Lights come on floor by floor on the way down */
  const wall=o.full?'#43082a':'#1d184a',off=o.full?'#6d2047':'#3a3180',pane=o.full?'#541337':'#2a2363',slab=o.full?'#ffe3ea':'#e4e0fb',HI='#fff3cf';
  dots(null,D,14,(X,Y)=>7.6*Math.max(0,(Y-330)/800));[[90,250],[40,340],[60,440],[1000,230],[330,210],[1036,330],[250,200],[170,190]].forEach(([a,b],i)=>ci(a,b,i%3?3:5,L));
  const me=i=>hot(i)&&!o.win,N=(i,n)=>lit(f[i],n);
  const poly=(p,col)=>{x.fillStyle=col;x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.closePath();x.fill()};
  const tree=(X,r)=>{x.fillStyle=wall;x.fillRect(X-4,920,8,40);ci(X,912,r,D);ci(X-r*.3,912-r*.3,r*.5,M)};
  /* floor names down the left, like the directory by an elevator */
  const names=(by,fh,X)=>{for(let i=0;i<8;i++){const y=by+(i+.5)*fh,h=me(i);x.textAlign='right';x.font=F1(600,37);if(h){const w=x.measureText(NAMES[i]).width,t=fh*.43;x.fillStyle=HOT;x.beginPath();x.roundRect(X-w-22,y-t,w+36,2*t,[12,0,0,12]);x.fill();poly([[X+13,y-t],[X+36,y],[X+13,y+t]],HOT)}x.fillStyle=on(i)?'#fff':(o.full?'#b87796':'#8178c4');x.fillText(NAMES[i],X,y+12)}};
  const ground=()=>rr(0,956,W,60,0,wall);
  { /* glass tower on a low podium */
   const by=250,fh=FH,l=366,r=930;names(by,fh,296);rr(l-10,by-26,r-l+20,740,[16,120,0,0],slab);rr(l,by-16,r-l,740,[8,110,0,0],off);
   x.save();x.beginPath();x.roundRect(l,by-16,r-l,740,[8,110,0,0]);x.clip();for(let i=0;i<7;i++){const y=Math.round(by+i*fh),n=8,k=N(i,n),w=(r-l)/n;x.fillStyle=on(i)?(me(i)?HOT:M):off;x.fillRect(l,y-20,r-l,fh+20);for(let j=0;j<n;j++){x.fillStyle=j<k?GOLD:pane;x.fillRect(l+j*w+4,y+10,w-8,54);if(j<k){x.fillStyle=HI;x.fillRect(l+j*w+4,y+10,w-8,10)}}}x.restore();
   rr(l-15,by-26,17,740,[10,0,0,0],wall);
   {const y=by+7*fh;rr(334,y-4,690,12,4,slab);x.fillStyle=on(7)?(me(7)?HOT:M):off;x.fillRect(342,y+8,674,110);const n=6,k=N(7,n),w=(r-l)/8;for(let j=0;j<n;j++){x.fillStyle=j<k?GOLD:pane;x.fillRect(l+j*w+4,y+30,w-8,46);if(j<k){x.fillStyle=HI;x.fillRect(l+j*w+4,y+30,w-8,9)}}
    /* the entrance, at the far right */
    const dx=901,lit=on(7);rr(dx-107,y+8,214,40,[0,0,8,8],'#d42b3a');text('EMERGENCY',y+39,F2(700,33),'#fff',194,null,dx);rr(dx-66,y+48,132,70,0,wall);for(const q of[-60,3]){x.fillStyle=lit?GOLD:pane;x.fillRect(dx+q,y+54,57,60)}x.fillStyle=lit?INK:slab;x.fillRect(dx-11,y+76,5,18);x.fillRect(dx+6,y+76,5,18)}tree(1048,22);ground()}
 }
 {x.fillStyle=INK;x.fillRect(0,dark?1012:1000,W,H)}const tc=dark?'#f0c674':INK;text('GRAM SLAM',126,F1(600,108),tc,W-140,dark?null:PAPER);
 /* two lines only: the result, and which game it was */ text(o.name,1168,F1(600,116),o.full?'#fff':K.name,W-120);text(o.sub,1250,F2(700,46),GOLD,W-140);return c}

root.Card = { draw, lit, FH };
})(self);
