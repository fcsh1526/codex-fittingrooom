// Mira Rain 01. Vector animatic, 540x960 world, 24fps. Node + @napi-rs/canvas + ffmpeg.
const {createCanvas,Path2D}=require('@napi-rs/canvas'), fs=require('fs'), cp=require('child_process'),path=require('path')
const out=process.argv[2], {PI,sin,cos,sqrt,atan2,abs,min,max,exp}=Math
let c,seed=301,rand=()=>((seed=seed*16807%2147483647)/2147483647),cl=x=>max(0,min(1,x)),mix=(a,b,v)=>a+(b-a)*v
const ramp=(v,a,b)=>{let f=cl((v-a)/(b-a));return f*f*(3-2*f)}
let t,S=(a,b)=>ramp(t,a,b),pulse=(a,b,c,d)=>S(a,b)-S(c,d),bump=(a,w)=>exp(-((t-a)**2)/(w*w))
const L=(x,y,u,v,...colors)=>{let g=c.createLinearGradient(x,y,u,v);colors.forEach((s,i)=>g.addColorStop(i/(colors.length-1),s));return g}
function save(x=0,y=0,a=0,s=1,h=s){c.save();c.translate(x,y);c.rotate(a);c.scale(s,h)}
const end=()=>c.restore()
function style(fill,stroke,w=1){if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.lineWidth=w;c.strokeStyle=stroke;c.stroke()}}
function P(str,f,l,w=1){let p=new Path2D(str);if(f){c.fillStyle=f;c.fill(p)}if(l){c.strokeStyle=l;c.lineWidth=w;c.stroke(p)}}
function E(x,y,w,h,f,l,b,a=0){c.beginPath();c.ellipse(x,y,max(.01,w),max(.01,h),a,0,2*PI);style(f,l,b)}
function R(x,y,w,h,f){c.fillStyle=f;c.fillRect(x,y,w,h)}
function line(col,w,...xy){c.beginPath();c.moveTo(xy[0],xy[1]);for(let i=2;i<xy.length;i+=2)c.lineTo(xy[i],xy[i+1]);style(null,col,w)}
function glow(x,y,r,col){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');E(x,y,r,r,g)}
function ctx(canvas){c=canvas.getContext('2d');c.lineCap=c.lineJoin='round'}
const ink='#302635',red='#b72e32',skin='#f7b38d',gold='#ffc237',burn='#be5b13',milk='#fff7dc'
const bg=createCanvas(1080,1920)
function street(){
 ctx(bg);c.scale(2,2)
 R(0,0,540,960,L(0,0,0,960,'#193344','#607d8a','#223b50'))
 // Evening shop behind misted panes.
 for(let x=-130;x<650;x+=233){
   R(x,32,213,549,L(x,20,x+170,572,'#233e50','#527485','#2c434a'))
   R(x+10,48,192,259,L(0,49,0,320,'#142c3e','#3a515a','#657a7c'))
   for(let i=0;i<10;i++){
     let u=x+rand()*190, y=130+rand()*310
     R(u,y,8+rand()*21,340-y,'#26384638')
     if(rand()>.4){glow(u,y,22,'#ffc17949');E(u,y,3+rand()*4,5,'#ffc7878a')}
   }
   for(let y of [302,396,484,550]){
     R(x+2,y-60,208,61,L(0,y-60,0,y,'#24394952','#243848a9'))
     for(let j=x+10;j<x+186;j+=10+rand()*18){
       let h=12+rand()*35
       R(j,y-h,rand()*11+7,h,['#947668','#a0856b','#2f4452','#576e72'][Math.floor(rand()*4)])
     }
     R(x,y,210,9,'#1b3544');R(x,y,210,2,'#edb27956')
   }
   for(let u of [x+55,x+153]){
     let y=u%103+105
     line('#162b35',2,u,0,u,y);glow(u,y+14,76,'#ffbd7399')
     E(u,y+11,10,12,'#ffe6a9');P(`M${u-23} ${y+9} q23 -44 46 0Z`,'#254150')
     line('#fdd09a',2,u-22,y+9,u+22,y+9)
   }
   for(let i=0;i<26;i++){let a=x+9+i*7.7,b=65+26*cos(i*.21);E(a,b,1+rand()*3,2.8,'#ffdc9eae');glow(a,b,12,'#ffbd6e79')}
   R(x+15,28,4,524,'#243d49');R(x+101,28,6,534,'#213e4a')
   R(x-18,0,26,660,'#132e3b');R(x-15,0,2,670,'#6c8a91')
   R(x-9,0,5,680,'#315059')
 }
 R(0,0,540,650,L(0,0,0,650,'#254e654a','#42759220','#27485a75'))
 for(let [y,h,f] of [[555,18,'#193540'],[570,3,'#567685'],[573,94,'#213e4b'],[650,26,'#132e3a'],[676,11,'#557381']]) R(0,y,540,h,f)
 for(let x=5;x<550;x+=119){R(x,581,108,60,'#132f3c');R(x+3,583,103,57,'#2b4953')}
 // Rain-washed flagstones and vertical reflections.
 R(0,687,540,280,L(0,686,0,955,'#335463','#638391','#284657'))
 for(let x of [30,153,291,484])for(let j=0;j<140;j++){
   let y=690+rand()*275,u=x+rand()*60-30+(y-690)*.06
   R(u,y,rand()*33,rand()*2+1,rand()<.6?'#ffcb8132':'#23394c2f')
 }
 for(let y of [701,737,810,937]){line('#18374780',1.8,0,y,540,y);line('#bac9c971',1,0,y+2,540,y+2)}
 for(let i=-4;i<=5;i++){let x=292+i*109;line('#23394b62',1,x,688,292+i*233,960)}
 for(let i=0;i<460;i++){let a=rand()*540,y=680+rand()*283;R(a,y,2+rand()*43,rand()*1.4+.3,rand()>.6?'#d0f6ff50':'#19374b28')}
 // Glints and soft focus in the distance.
 for(let i=0;i<85;i++){let x=rand()*540,y=rand()*555;glow(x,y,10+rand()*14,'#ffbd733e');E(x,y,rand()*4+1,rand()*3+1,'#ffe1af7e')}
 const soft=createCanvas(1080,1920);ctx(soft);c.filter='blur(5px)';c.drawImage(bg,0,0);c.filter='none'
 c.fillStyle='#18394d42';c.fillRect(0,0,1080,1920)
 return soft
}
const city=street(),drops=Array.from({length:430},()=>[rand()*640,rand()*1050,620+rand()*440,rand()*1.3,rand()]),ripples=Array.from({length:56},()=>[540*rand(),695+rand()*270,rand()])
function puddles(){
 for(let [x,y,f] of ripples){
  let a=(t*1.67+f)%1
  if(a>.67)continue
  c.globalAlpha=.55*(1-a/.67);E(x,y,1+a*22,1+3.4*a,null,'#d1f2ff',1)
  if(a<.12)line('#dbfaff',1.5,x-3,y-3,x,y,x+3,y-4)
 }c.globalAlpha=1
}
function weather(s){
 const {tx,ty}=s
 for(let [a,b,v,w,f] of drops){
   let y=(b+t*v)%1050-40,x=(a+650-.072*y)%640-50
   if(y>ty-6&&abs(x-tx)<183)continue
   if(y>710&&abs(x-tx)<210)continue
   line(f>.8?'#d6f3ff9d':'#d5efff4c',.45+w*.7,x,y,x-1.3,y+8+14*f)
 }
}
function parasol(s){
 const {ux,uy,tilt}=s
 save(ux,uy,tilt)
 line('#292431',5,0,-294,0,13);line('#f8dcca',1.3,-1,-276,-1,10)
 P('M0 -8 V26 C0 49 -27 49 -27 29',null,ink,10)
 P('M0 -8 V26 C0 49 -27 49 -27 29',null,'#9b2924',6)
 line('#f5ab63',3,-4,13,4,13)
 line(ink,6,0,-309,0,-275);E(0,-309,3,4,'#e3a157')
 P('M-188 -181 Q-174 -289 0 -295 Q174 -289 188 -181 Q-1 -143 -188 -181','#821b2c')
 for(let i=-2;i<=2;i++)line('#532239',1.7,0,-176,i*90,-180+abs(i)*2)
 let ends=[-188,-119,-39,39,119,188]
 for(let i=0;i<5;i++){
   let a=ends[i],b=ends[i+1],y=-182+9*(1-Math.pow(a/188,2)),z=-182+9*(1-Math.pow(b/188,2))
   let edge=(v)=>[v*.67,-288,v*.97,-217]
   let [ax,ay,ex,ey]=edge(a),[bx,by,fx,fy]=edge(b)
   let p=`M0 -295 C${ax} ${ay} ${ex} ${ey} ${a} ${y} Q${(a+b)/2} ${(y+z)/2-28} ${b} ${z} C${fx} ${fy} ${bx} ${by} 0 -295`
   let g=L(0,-286,0,-175,...[['#ff7360','#e22c34'],['#ff5442','#b7112d'],['#ff6556','#e32737'],['#f63936','#bc1830'],['#db3139','#941833']][i])
   P(p,g,'#8d1a2d',1)
   let d=cl(((t*1.9+i*.32)%1));E(a,y+1,2,2,ink);E(a,y+3+d*d*54,1.35,3,'#c8f5ff')
 }
 P('M-162 -230 Q-122 -281 -40 -286',null,'#ffb8a0',3)
 E(0,-295,7,4,'#942237')
 for(let i=0;i<33;i++){let x=sin(i*17.2)*150,y=-273+(i*31%63)+abs(x)*.18; if(y<-200&&abs(x)<(y+293)*2.5)E(x,y,1.8,2.5,'#ffdcd299')}
 end()
}

const tan='#b96030',cocoa='#713321',cream='#fff3da'
function beat(a,d,b){let u=(t-a)/d;return u>=0&&u<=1?sin(PI*u)**.65*sin(2*PI*u*b):0}
function dogMotion(){
 let waiting=pulse(5.25,5.68,5.79,5.97)+pulse(7.55,8.04,9.08,9.25)
 let shake=beat(5.77,.72,2.3)+beat(9.09,.67,2.25)
 let chill=(1-S(3.2,4.25)), jog=chill*(sin(t*43)+sin(t*32)),wag=S(4.1,4.8)
 let dx=397+1.3*jog-7*waiting+shake*9-17*S(10.3,11.5)
 let dy=631+jog-7*wag+21*waiting+4*abs(shake)-7*S(10.6,11.65)
 let ang=-.16-.19*pulse(.38,.96,2.41,3.6)+.36*waiting+.57*shake+.56*pulse(6.57,7,7.5,7.99)+.41*S(10.17,10.65)-.60*S(11.15,11.52)
 return {dx,dy,ang,jog,wag,waiting,shake}
}
function puppy(){
 let {dx,dy,ang,jog,wag,waiting,shake}=dogMotion()
 let swing=sin(t*(t<4?5:9))*.24*wag+.12*sin(16*t)*wag
 // Tail and haunch, four planted paws.
 save(433,756,-.06-.58*wag+swing)
 P("M0 0 Q46 28 57 -13",null,cocoa,21);P("M0 -1 Q46 27 57 -15",null,tan,18)
 P("M51 -2 Q57 -9 58 -20",null,cream,16);end()
 E(426,747,41,38,L(403,702,458,783,'#e8a064','#a44e27','#6d3426'),cocoa,2)
 E(434,779,26,10,'#f6dbc0',cocoa,1.7)
 P('M370 651 Q353 672 354 700 Q353 733 373 749 L410 760 Q451 758 445 727 Q436 675 422 654Z',L(355,672,445,714,milk,cream,'#d6bba4'),cocoa,1.5)
 P('M404 663 Q435 680 443 718 Q434 734 421 725 Q398 704 404 663',tan)
 for(let i of [0,1]){
  save(371+i*37,709,0,1,1)
  P('M-14 0 Q-11 26 -11 60 C-25 60 -24 80 -14 80 Q-4 83 11 80 Q17 78 10 64 L12 10',L(-14,4,13,42,'#fff5db','#efd4b8','#c6a38f'),cocoa,1.6)
  E(-4,74,16,7,'#fff0d5');line('#b89378',1,-11,79,-10,74);line('#b89378',1,-3,80,-3,75);end()
 }
 P('M362 668 Q383 686 422 670 L410 693 L403 688 L390 704 L379 693 L372 696Z',cream)
 save(dx,dy,ang)
 P("M-35 28 Q-1 44 33 27 L35 41 Q3 61 -36 42Z",'#bf2028','#69262b',2)
 E(-7,50,7,8,'#fdb23e','#9b4c2d',1.6);E(-9,48,2,2,'#fffde1')
 // Wet ears follow the head with a lag.
 for(let dir of [-1,1]){
   let flop=beat(5.85,.77,2.3)+beat(9.17,.72,2.25)
   save(dir*34,-26,dir*(-.09-.58*abs(shake)-.75*waiting)+.78*flop,dir,1)
   P('M-9 1 C19 -14 39 14 34 49 Q28 73 10 61 Q-4 50 -6 27Z',L(0,0,32,60,'#aa5025','#793824','#4e2b28'),'#492630',2)
   P('M8 4 Q29 10 27 41 Q23 22 8 17Z','#c56f35')
   if(t<5.8)for(let r=0;r<2;r++)E(17+r*7,62+((t*27+r*14)%33),1.25,3.3,'#ddfaff')
   end()
 }
 P('M-44 5 C-52 -19 -39 -48 -6 -48 L-13 -55 L0 -50 L6 -56 L16 -48 Q46 -41 46 -8 Q49 28 18 40 Q-29 51 -44 5',L(-14,-42,17,31,'#eaa35f','#bb5f25','#79321e'),cocoa,1.6)
 P('M-11 -47 Q-3 -44 4 -47 C-1 -24 12 -20 7 -1 Q9 11 28 13 Q18 43 -9 42 Q-36 39 -39 9 Q-13 6 -11 -47',cream)
 let closed=max(pulse(.08,.17,.25,.36),pulse(5.66,5.81,6.39,6.58),pulse(9.01,9.12,9.75,9.95),bump(10.9,.09))
 let turn=shake*13-6-3*S(10.54,11.4)
 for(let dir of [-1,1]){
  save(dir*21+turn,-6)
  E(0,-1,13,15,'#88381975')
  P('M-7 -14 Q0 -20 6 -16',null,'#f6bc75',2.8)
  if(closed>.61)P("M-8 1 Q0 7 9 0",null,ink,3.8)
  else {
   E(0,0,9,10,'#fff0c7');E(-1.3,-1.8,8.5,9.5,'#301a1b');E(-3,-3,6,7,'#1c1720')
   E(-4,-5,2.9,3,'white');E(2,1,1.3,1.4,'#ffdfc2')
  }end()
 }
 let tongue=wag*(1-cl(waiting+.85*closed+pulse(5.7,5.8,6.8,7.15)+pulse(8,8.14,10.25,10.52)))
 save(turn*1.4-2,7+3*waiting)
 E(0,15,17-10*waiting,8+7*tongue,'#572231')
 if(tongue>.08){E(1,18,9,(10+sin(t*15)*2)*tongue,'#ef7478');line('#ad4953',1,1,16,1,19+4*tongue)}
 E(-9,6,15,12,cream);E(9,6,15,12,cream)
 P('M-11 -5 C-10 -12 10 -12 11 -5 Q9 2 0 5 Q-10 2 -11 -5','#241d27');E(-4,-6,4,2,'#877570')
 for(let d of [-1,1])for(let j=0;j<3;j++)E(d*(10+(j%2)*5),6+3*j,.91,.9,'#8d6551')
 end();end()
}

function pose(){
 let down=S(3.0,4.93), cover=S(3.22,4.5), hood=S(2.18,2.96)
 let shock=pulse(6.08,6.29,6.49,7.39)+.53*pulse(9.37,9.56,9.73,10.2)
 let anticipate=pulse(7.78,8.22,9.33,9.83)
 let lean=pulse(4.84,5.55,6.09,6.28)+S(10.64,11.63)
 let tug=S(8.35,8.79),tight=S(8.41,8.81)-S(10.24,11.17)
 let hipX=179-63*down,hipY=494+193*down+sin(3.9*t)*1.2
 let angle=.018+.645*down+.113*lean+.081*S(10.72,11.67)-.17*shock-.058*anticipate
 let h=231-29*down
 let point=(x,y)=>[hipX+x*cos(angle)-y*sin(angle),hipY+y*cos(angle)+x*sin(angle)]
 let [hx,hy]=point(0,-h)
 let roll=.025+.30*S(.68,1.58)-.108*down-.135*lean-.33*shock+.12*anticipate+.31*pulse(10.24,10.74,11.04,11.55)+.16*S(11.17,11.7)
 let ux=280+66*cover+2*sin(t*3),uy=380+114*down+sin(t*3.2)*2+5*shock
 let tilt=-.36+.58*cover+.022*sin(t*3)
 return {hipX,hipY,point,angle,down,cover,hood,hx,hy,h,roll,tight,tug,shock,lean,ux,uy,tilt,tx:ux+239*sin(tilt),ty:uy-243*cos(tilt)}
}
function knee(x,y,X,Y,l,side=1){
 let d=Math.hypot(X-x,Y-y),j=side*sqrt(max(0,l*l-.25*d*d))/max(1,d)
 return [(x+X)/2+(Y-y)*j,(y+Y)/2-(X-x)*j]
}
function legs(s){
 let {hipX:x,hipY:y,down:q}=s
 for(let i of [1,0]){
   let a=x+16*i-9,b=y+3*i,fx=152+60*i,fy=765-4*i
   let [k,v]=knee(a,b,fx,fy,135+4*q)
   let shade=i?'#172433':'#2d3c53'
   line(ink,54,a,b,k,v,fx,fy-33);line(shade,50,a,b,k,v,fx,fy-33)
   line(i?'#344258':'#455771',5,a,b-17,k+14,v,fx+16,fy-44)
   save(fx,fy)
   P('M-25 -51 L22 -52 L19 1 Q22 10 42 14 Q56 19 54 31 Q38 39 -24 34 Q-30 25 -22 2Z',L(-24,0,35,0,'#922335','#ed4938','#ba1a30'),ink,1.7)
   P('M-25 26 Q20 34 54 24 L55 34 Q33 39 11 37 L-26 36Z','#2a2431')
   line('#f88351',3,-21,-45,19,-46);line('#ffb9a5',2,-14,-39,-14,-7)
   E(34,18,8,2,'#ff998460',null,0,.24)
   end()
 }
}
function coat(s){
 let {point,angle,down:q,hipX:x,hipY:y,h}=s
 // Skirt panels cover the hip and fan onto the bent knee.
 let [a,b]=point(-48,-38),[d,e]=point(51,-37)
 let [k,l]=knee(x-9,y,152,765,135+4*q)
 let r=mix(x+71,k+22,q),v=mix(y+103,l-22,q)
 let left=x-69+8*q,low=y+105-47*q
 P(`M${a} ${b} Q${x-58} ${y-6} ${left} ${low} Q${x+7} ${low+9} ${r} ${v} Q${r-12*q} ${v-64} ${d} ${e} Z`,L(left,y,r,y,'#ae4e0f','#ffbd16','#ffca24'),'#a65012',1.6)
 P(`M${left+5} ${low-9} Q${x+18} ${low-7} ${r-3} ${v-8}`,null,'#ffe466',2)
 save(x,y,angle,1,(h-66)/165)
 let g=L(-55,-50,54,-77,'#b75811','#f8a612','#ffcc28','#ffde58')
 P('M-52 8 Q-46 -26 -48 -78 C-55 -153 -50 -160 -16 -176 L24 -176 Q56 -161 55 -128 L50 -72 L58 5 Q7 24 -52 8',g)
 P('M-51 6 Q-46 -26 -48 -78 C-55 -153 -50 -160 -16 -176 M24 -176 Q56 -161 55 -128 L50 -72 L58 5',null,'#a45412',1.5)
 P('M-32 -126 Q-37 -52 -23 -28 L-46 -7 L-49 -82Z','#b65a134c')
 P('M34 -103 Q45 -89 44 -84 L29 -79Z','#e98a12')
 P('M-40 -39 Q-16 -25 14 -33 Q-17 -19 -40 -24Z','#bd5c184d')
 // Center front, snaps and pocket flaps.
 line('#ad5517',2,18,-155,17,4);line('#ffe478',2,13,-149,12,6)
 for(let z=-136;z<8;z+=33){E(24,z,3.2,3.3,'#a95c17');E(24,z-1,2.1,2.1,'#ffe48d')}
 save(-28,-22,.11);P('M-13 -1 L24 -8 L24 7 L-14 14Z','#ef9419','#b45a13',1.5)
 line('#ffe058',2,-13,-2,24,-9);E(5,4,2.2,2,'#ffec98');end()
 P('M-17 -185 L-19 -162 L13 -145 L32 -170 L22 -186Z','#b15111')
 end()
 // The hem's front seam continues across the fold.
 let z=point(16,2)
 line('#cd7313',1.6,...z,mix(x+15,r-12,q),mix(low,v,q))
}
function sleeve(shoulder,palm,side,near){
 let [ax,ay]=shoulder,[bx,by]=palm
 let [mx,my]=knee(ax,ay,bx,by,near?92:100,side)
 let theta=atan2(by-my,bx-mx),ex=bx-13*cos(theta),ey=by-13*sin(theta)
 let g=L(mx-19,my-11,mx+21,my+9,near?'#ffe45c':'#e68b10','#ffb914',near?'#e98a0c':'#cb7110')
 line('#9c4915',40,ax,ay,mx,my,ex,ey)
 line(g,37.8,ax,ay,mx,my,ex,ey)
 line('#ffea8c8c',2.1,ax-8,ay-8,mx-10,my-7)
 save(mx,my,theta)
 P('M-9 -17 L13 -9 L-3 -5 L7 6 L-11 13 L-4 4 L-9 0 L0 -8Z','#b752133f')
 end()
 save(ex,ey,theta)
 P('M-11 -19 L7 -16 L7 15 L-11 19Z','#ee9115','#b45a12',1.3)
 line('#ffda45',2,2,-15,2,15);E(-5,-7,2.5,2.5,'#ffdf87');end()
}
function grip(x,y,a,closed=true){
 save(x,y,a)
 if(closed){
 P('M-12 7 C-16 1 -11 -12 -4 -11 Q-2 -17 4 -14 L8 -10 Q16 -9 14 -4 L13 7 Q10 15 -2 12 L-11 9Z',skin,'#9a513f',1.4)
 for(let i=-1;i<2;i++)line('#ba6454',1.1,5,i*5,13,i*5)
 P('M-6 -8 Q6 -13 6 -6 L-2 -2','#ffd0a7','#b86e50',1.2)
 }else{
 P('M-11 2 Q-10 -8 -3 -12 Q1 -16 3 -9 L1 -3 L14 0 Q19 3 11 5 L6 6 Q13 13 3 14 Q-3 16 -11 6Z',skin,'#a7553d',1.2)
 }
 end()
}

function eye(x,y,f,closed,look,w){
 save(x,y,0,w,1)
 let v=1-closed
 P(`M-9 ${-11-f*3} Q1 ${-14-f*7} 9 ${-11-f*5}`,null,'#502832',2.25)
 if(v>.15){
  save(0,0,0,1,v)
  P('M-10 -1 Q-1 -11 9 0 Q3 9 -10 -1','#fff6dc')
  E(2,look,5.9,6.4,'#603233');E(2,look,4.2,5.35,'#261c2a')
  E(4,look-2,1.65,1.9,'#fffbe2');E(.3,look+2,.8,.8,'#f7b35a')
  end()
 }
 P(`M-12 -3 Q-6 ${3-12*v} 0 ${2-7*v} Q7 ${2-6*v} 10 0`,null,'#341c24',2.3)
 line(ink,1.5,-7,-1-1*v,-12,-5)
 end()
}
function face(s){
 let {hx:x,hy:y,roll,hood,tight:j,shock}=s
 let surprised=pulse(6.18,6.43,6.92,7.79), prepare=pulse(7.76,8.14,9.46,9.66)
 let shut=max(bump(1.66,.085),bump(3.88,.095),pulse(6.03,6.13,6.44,6.64),pulse(9.26,9.39,9.75,9.9),.96*pulse(11.36,11.58,12.06,12.4))
 let smile=cl(1-pulse(.74,1.5,1.88,2.4)-pulse(6.05,6.19,9.85,10.62))
 let gaze=2.1-1.3*s.down-2*surprised
 save(x,y,roll)
 // The lining is visible below the chin both before and after the hood rises.
 P('M-22 35 L-22 71 L8 82 L24 67 L20 29Z','#d87d5b')
 E(-26,63,49,21,'#c8680b',null,0,.18)
 E(-15,59,52,19,'#ffbb18',null,0,.16)
 P('M-50 53 Q-9 68 18 56 L16 75 Q-34 72 -50 53','#ffde44')
 let H=hood
 function rim(){
  let top=43-109*H
  return `M-33 75 Q-67 56 -61 ${top+22} C-52 ${top-12} 11 ${top-24} 40 ${top+8} Q65 ${top+29} 46 44 Q26 72 15 75 Z`
 }
 if(H>0)P(rim(),L(-55,-8,46,4,'#ee8906','#ffb416','#ffdd3c'),'#9e4d13',1.6)
 E(-28,4,26,40,'#231d2a')
 E(-43,20,18,19,'#302231');E(-48,14,13,11,'#46303c')
 E(-21,-12,30,34,'#281d2b')
 P('M-29 -17 Q-25 -44 11 -38 C38 -36 42 -14 43 8 Q42 30 26 43 C13 54 -17 37 -26 20Z',L(-27,1,43,16,'#c86f52','#f6a983','#ffcfaa'),'#703439',1.1)
 E(-26,8,9,12,'#ef9b7e');E(-27,9,4,7,'#d87660')
 E(-26,20,2.5,3.5,'#ffeba2','#a46831',.65)
 // Fringe and tucked strands.
 P('M-27 12 C-35 0 -54 -21 -25 -42 Q11 -64 37 -32 Q45 -24 44 -6 Q32 -19 13 -33 C5 -18 -15 -21 -22 -5 L-19 19Z','#291e2b')
 P('M-33 -4 Q-43 -42 6 -44 Q-29 -35 -33 -4','#503546')
 P('M11 -38 Q-2 -23 -19 -19 M-20 -9 Q-27 5 -16 27 M21 -38 Q37 -31 40 -13',null,'#553642',1.4)
 glow(-3,17,13,'#ee6e656e');glow(36,16,9,'#f0766960')
 eye(0,-.8,surprised+prepare*.4,shut,gaze,1)
 eye(31,-1,surprised+prepare*.4,shut,gaze,.72)
 P('M19 3 L23 11 L17 12',null,'#c16c5c',1.36)
 if(surprised>.25)E(18,25,3.8,5.5*surprised,'#883136')
 else{
 P(`M7 23 Q17 ${20+12*smile} 27 22 Q18 ${22+7*smile} 7 23`,'#b43444','#963138',1.65)
 if(smile>.78)P('M11 25 Q17 28 24 24 Q18 30 11 25','#ffe5ce')
 }
 if(H>.01){
   let top=47-100*H+38*j,bot=60-42*j,left=-48+23*j,right=49-3*j
   let opening=`M${left} ${(top+bot)/2} C${left} ${top-5} ${right-12} ${top-8} ${right} ${top+9} Q${right+9-7*j} ${bot-9} ${19} ${bot} Q${left+6} ${bot+4} ${left} ${(top+bot)/2}Z`
   // Cloth advances from behind the bun around the hair and finally cinches.
   if(H<.97){
    let y0=40-H*98
    P(`M-48 60 Q-70 ${y0} -34 ${y0-6} Q${-45+H*100} ${y0-18} ${-26+H*72} ${y0} Q-33 ${y0-9} -41 6 Q-40 45 -22 57Z`,'#ffbd16')
   }else{
    let p=new Path2D(rim()+' '+opening)
    c.fillStyle=L(-51,0,52,16,'#e67e08','#ffb515','#ffe24a')
    c.fill(p,'evenodd')
    P(opening,null,'#ca6916',3.6);P(opening,null,'#ffdf56',1.8)
    P('M-49 -24 Q-27 -73 18 -60',null,'#ffe97b',3.7)
    if(j>.01){
     c.globalAlpha=ramp(j,.87,1)
     for(let i=0;i<7;i++){let a=-3+i*.46;line('#ae570e',1.4,11+38*cos(a),-3+21*sin(a),7+50*cos(a),-7+32*sin(a))}
     for(let i=-2;i<=2;i++)line('#c56612',1.8,10+i*10,23,8+i*14,32-abs(i)*2)
     c.globalAlpha=1
    }
   }
 }
 end()
}
function cordHand(s){
 let {point,h,hx,hy,roll,down:q,hood,tug,tight}=s
 let xx=hx-13-15*sin(roll),yy=hy+54
 let pull=pulse(7.96,8.34,10.12,10.94)
 let wx=xx-12-42*tug,wy=yy+23+44*tug
 for(let i of [0,1]){
   let u=i?20:-19,v=hy+(hood>.95?53:64)-tight*11
   let a=hx+u-17*sin(roll),b=v+sin(roll)*u
   if(i&&!hood)b-=5
   let d=mix(a+sin(t*4+i)*4-q*9,wx+(i?4:-3)-12*tug,pull),e=mix(b+66+tight*52,wy+26,pull)
   E(a,b,3.3,3.3,'#714419')
   let cord=pull>.83?`M${a} ${b} L${wx+(i?3:-3)} ${wy} L${d} ${e}`:`M${a} ${b} Q${mix(a,d,.42)+sin(t*3.4+i)*3} ${(b+e)/2} ${d} ${e}`
   P(cord,null,'#a4632f',4.2);P(cord,null,'#fff2bf',2.5)
   E(d,e,3.7,5,'#393043');line('#ffeba4',1.6,d-2,e,d+2,e)
 }
 let arm=point(-31,-h+87)
 let a=point(-56,-h+252)
 let f=S(1.5,2.17),r=S(2.11,2.85),release=S(2.91,3.74)
 let fx=mix(a[0],hx-51+86*r,f),fy=mix(a[1],hy+46-106*r-14*sin(PI*r),f)
 fx=mix(fx,mix(a[0],hx-61,q),release);fy=mix(fy,mix(a[1],hy+148,q),release)
 fx=mix(fx,wx,pull);fy=mix(fy,wy,pull)
 let [ax,ay]=arm
 // Direct elbow path avoids an IK flip as the wrist crosses the shoulder.
 let normal=knee(ax,ay,fx,fy,89,-1)
 let up=cl(f*1.65)*(1-release)
 let midX=mix(normal[0],hx-111+40*r,up),midY=mix(normal[1],hy+85-80*r,up)
 let resting=S(3.3,4.8)
 midX=mix(midX,mix(hx-103,hx-109,pull),resting)
 midY=mix(midY,hy+146-15*pull,resting)
 let aa=atan2(fy-midY,fx-midX)
 let X=fx-9*cos(aa),Y=fy-9*sin(aa)
 for(let [w,k] of [[42,'#954614'],[39,L(midX-20,midY-20,midX+30,midY+16,'#ffe36a','#ffbd14','#e58008')]]){
   line(k,w,ax,ay,midX,midY,X,Y)
 }
 line('#fff4a864',2.1,ax-10,ay-10,midX-14,midY-3)
 save(midX,midY,aa);P('M-10 -16 L14 -8 L-1 -4 L10 7 L-13 13 L-2 5Z','#be5b1266');end()
 save(X,Y,aa)
 P('M-16 -19 L5 -17 L6 16 L-16 19Z','#ee9216','#aa5113',1.4);line('#ffea8b',2,-11,-17,-11,17);E(-3,-8,2.8,2.8,'#ffe48a')
 end()
 grip(fx,fy,aa,up>.4||pull>.37)
}
function woman(s){
 legs(s)
 sleeve(s.point(26,-s.h+87),[s.ux,s.uy],-1,false)
 coat(s);face(s);cordHand(s);grip(s.ux,s.uy,.05,true)
}


// The near ear throws an arc; a separate fan comes off the far ear.
const beads=Array.from({length:48},()=>[rand(),rand(),rand(),rand(),rand()])
function drop(x,y,r,a,k){
 save(x,y,a)
 E(0,0,r*k,r,'#80d8efed','#276b85cc',.6)
 E(.13*r,-.3*r,.73*k*r,.45*r,'#ebffff');end()
}
function spray(s){
 for(let i=0;i<2;i++){
   let v=t-[5.84,9.145][i]
   if(v<0||v>1.92)continue
   for(let [j,[a,b,d,e,f]] of beads.entries()){
    let hit=j<14,back=j>=31
    let u=(v-(j%7)*.019-(j%2)*.18)/(.234+a*.052)
    if(u<0||u>1.06)continue
    let x=back?428+8*b:368+12*b,y=592+20*f
    let X=hit?s.hx+(i?41:12)+d*11-5:back?452+59*d:301+48*d
    let Y=hit?s.hy+(i?34:12)+e*18-9:631+90*e
    let arc=(hit?18:30)+38*b
    if(u<=1)drop(mix(x,X,u),mix(y,Y,u)-4*arc*u*(1-u),1.1+2.3*f,atan2(Y-y-4*arc*(1-2*u),X-x),1.25+1.35*d)
   }
   for(let [j,[a,b,d,e,f]] of beads.slice(0,19).entries()){
    let u=(v-.24-.23*d)/(.24+a*.25);if(u<0||u>=1)continue
    let x=s.hx+(i?42:12)+u*(17+52*b),y=s.hy+(i?32:12)+u*(147*e-126)+136*u*u
    drop(x,y,(1-u*u)*(1.1+2.25*f),atan2(147*e-126+272*u,17+52*b),1.6)
   }
   for(let j=0;j<3;j++){
    let u=(v-.27-j*.08)/(.88+j*.22);if(u<=0||u>1)continue
    let x=s.hx+(i?35:10)-j*(i?4:7)+(i?-12:6)*u*u
    drop(x,s.hy+(i?27:11)+(i?6:3)*j+u*u*(i?25:22),2.9*(1-u**4),1.4,1.35)
   }
 }
}
function paint(canvas,n){
 ctx(canvas);t=n/24
 let s=pose(),q=S(3.35,5.46)-.135*S(10.5,12.48)
 let w=n<30?322:540-199*q,cc=n<30?310:270+29*q,bottom=n<30?916:960-131*q
 let z=canvas.width/w
 save();c.scale(z,z);c.translate(w/2-cc,w*16/9-bottom)
 c.drawImage(city,0,0,540,960);puddles()
 E(202,796,109,14,'#06122871');E(414,792,97,16,'#0a172c78')
 weather(s);parasol(s);woman(s);puppy();spray(s);end()
}
async function movie(){
 const enc=cp.spawn(process.env.FFMPEG||'ffmpeg',['-v','error','-y','-f','rawvideo','-pixel_format','rgba','-video_size','1080x1920','-framerate','24','-i','pipe:0','-vf','scale=1080:1920:out_color_matrix=bt709,format=yuv420p,setsar=1','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','16','-preset','veryfast','-movflags','+faststart',path.join(out,'Mira_Rain_01_R1.mp4')],{stdio:['pipe','ignore','inherit']})
 const once=require('events').once,done=once(enc,'close'),canvas=createCanvas(1080,1920)
 for(let i=0;i<300;i++){
  paint(canvas,i)
  if(!enc.stdin.write(Buffer.from(canvas.data())))await once(enc.stdin,'drain')
 }
 enc.stdin.end()
 let [code]=await done;if(code!==0)throw Error('Encoder failed: '+code)
}
fs.mkdirSync(out,{recursive:true})
if(process.argv[3]==='movie')movie().catch(e=>{console.error(e);process.exitCode=1})
else{
 let canvas=createCanvas(540,960),sheet=createCanvas(5*198,4*352)
 let times=[.4,1.5,2.4,2.91,3.65,4.6,5.3,5.95,6.12,6.55,7,8.2,8.83,9.28,9.55,10.56,11,11.66,12,12.45]
 if(process.argv[4])times=process.argv.slice(4).map(Number)
 for(let [j,v] of times.entries()){
  paint(canvas,Math.round(v*24))
  if(process.argv[4])fs.writeFileSync(path.join(out,'f'+v+'.jpg'),canvas.toBuffer('image/jpeg',96))
  sheet.getContext('2d').drawImage(canvas,198*(j%5),352*Math.floor(j/5),198,352)
 }
 fs.writeFileSync(path.join(out,'proof.jpg'),sheet.toBuffer('image/jpeg',94))
}
