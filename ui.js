const N=1000,points=Array.from({length:N},(_,i)=>[(73*i+19*i*i)%1009,(91*i+37*i*i)%1013])
const dist=(i,j)=>Math.hypot(points[i][0]-points[j][0],points[i][1]-points[j][1])
const distance=t=>t.reduce((sum,a,i)=>sum+dist(a,t[(i+1)%N]),0)
function nearest(){
 const left=new Set(Array.from({length:N-1},(_,i)=>i+1)),t=[0]
 while(left.size){
  let best=Infinity,id
  for(const j of left){let d=dist(t.at(-1),j);if(d<best){best=d;id=j}}
  t.push(id);left.delete(id)
 }
 return t
}
const greedy=nearest(),reference=distance(DATA),initial=distance(greedy)
let route=DATA.slice(),undo=[],mode='ref',segment=0
function valid(t){
 return Array.isArray(t)&&t.length===N&&t[0]===0&&new Set(t).size===N&&t.every(x=>Number.isInteger(x)&&0<=x&&x<N)
}
function use(t,next){
 if(!valid(t)){toast(L('format'));return}
 undo.push([route,mode]);if(undo.length>60)undo.shift()
 route=t.slice();mode=next;count();render()
}
function improve(){
 let gain=1e-8,best
 for(let i=0;i<N-2;i++){
  const a=route[i],b=route[i+1],ab=dist(a,b)
  for(let j=i+2;j<N;j++){
   if(!i&&j===N-1)continue
   const c=route[j],d=route[(j+1)%N],saving=ab+dist(c,d)-dist(a,c)-dist(b,d)
   if(saving>gain){gain=saving;best=[i+1,j]}
  }
 }
 if(!best){toast(L('no'));return}
 const [i,j]=best
 segment=i-1;use([...route.slice(0,i),...route.slice(i,j+1).reverse(),...route.slice(j+1)],'2-opt')
}
function plot(){
 const cv=$('#map'),c=cv.getContext('2d'),xy=i=>[29+points[i][0],1035-points[i][1]]
 c.fillStyle='#0a2533';c.fillRect(0,0,1070,1070)
 for(let k=0;k<11;k++){c.fillStyle='#173948';c.fillRect(28+k*100,22,1,1017);c.fillRect(28,34+k*100,1010,1)}
 for(let i=0;i<N;i++){
  c.strokeStyle=`hsl(${159+i*.052} 75% 64%)`;c.lineWidth=2;c.beginPath();c.moveTo(...xy(route[i]));c.lineTo(...xy(route[(i+1)%N]));c.stroke()
 }
 for(let i=0;i<N;i++){let [x,y]=xy(i);c.fillStyle='#cffef3';c.fillRect(x-2,y-2,4,4)}
 c.strokeStyle='#ffb14e';c.lineWidth=6;c.beginPath()
 for(let i=0;i<=8;i++)c.lineTo(...xy(route[(segment+i)%N]))
 c.stroke()
 for(let id of [0,route[segment]]){c.fillStyle=id?'#ffcb77':'#f27069';c.beginPath();c.arc(...xy(id),9,0,Math.PI*2);c.fill()}
 $('#path').textContent=Array.from({length:9},(_,i)=>route[(segment+i)%N]).join(' → ')
 $('#step').value=segment
}
function render(){
 const len=distance(route)
 $main.innerHTML=head()+`<div class="layout"><article style="padding:10px"><canvas id="map" width="1070" height="1070" style="border-radius:14px;max-height:66vh;object-fit:contain;background:#0a2533;cursor:crosshair"></canvas>
 <div style="padding:12px" dir="ltr"><b id="path"></b><input type="range" min="0" max="999" aria-label="Segment" class="wide" id="step"></div></article>
 <aside class="stack"><div class="actions">${btn('ref',L('ref'),mode==='ref'?'primary':'')+btn('near',L('near'),mode==='near'?'primary':'')}</div>
 <div class="metric"><small>${L('length')}　·　1000 / 1000</small><div class="big" dir="ltr">${len.toFixed(3)}</div><small>Δ ${L('ref')}　${(len-reference).toFixed(3)}</small></div>
 ${[[L('near'),initial],[L('ref'),reference]].map(([k,v])=>`<div><div class="row"><span>${k}</span><b>${v.toFixed(3)}</b></div><div style="background:var(--hi);height:6px;border-radius:8px;width:${v/Math.max(initial,reference,len)*100}%"></div></div>`).join('')}
 <div class="actions">${btn('optimize','2-opt · '+L('step'),'primary')+btn('undo',L('undo'))}</div>
 <label>${L('format')}<textarea id="input" rows="3" maxlength="16000" dir="ltr" placeholder="0, 1, … 999"></textarea></label>
 <div class="actions">${btn('load',L('load'))+btn('export',L('export')+' TXT')}</div></aside></div>`
 $('#ref').onclick=()=>use(DATA,'ref');$('#near').onclick=()=>use(greedy,'near')
 $('#step').oninput=e=>{segment=+e.target.value;plot()}
 $('#undo').disabled=!undo.length;$('#undo').onclick=()=>{[route,mode]=undo.pop();render()}
 $('#optimize').onclick=improve
 $('#map').onclick=e=>{
  const box=e.currentTarget.getBoundingClientRect(),w=Math.min(box.width,box.height)
  let x=(e.clientX-box.left-(box.width-w)/2)*1070/w-29,y=1035-(e.clientY-box.top-(box.height-w)/2)*1070/w
  let best=Infinity
  route.forEach((v,i)=>{const d=Math.hypot(points[v][0]-x,points[v][1]-y);if(d<best){segment=i;best=d}})
  plot()
 }
 $('#load').onclick=()=>{const s=$('#input').value.trim()
  if(!/^\d+(?:[\s,，]+\d+)*$/.test(s))return toast(L('format'))
  use(s.split(/[\s,，]+/).map(Number),'custom')
 }
 $('#export').onclick=()=>download('tour.txt',route.join(' '))
 plot()
}
