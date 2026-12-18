(function(){
"use strict";
var PRE="../";
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function r2(v){return Math.round(v*100)/100}
function fmt(v,d){return (Math.round(v*Math.pow(10,d))/Math.pow(10,d)).toFixed(d)}
var NAMES={doc:"박사",asst:"조수 하루",fly:"초파리 연구원",robo:"주판봇",sia:"인턴 시아",moa:"인턴 모아"};
function say(who,mood,text){
  return '<div class="say" data-who="'+who+'"><img class="who" src="'+PRE+'assets/chars/'+who+'_'+mood+'.webp" alt="'+NAMES[who]+'" width="96" height="96"><div class="bub"><div class="name">'+NAMES[who]+'</div><p>'+text+'</p></div></div>';
}
function tile(label,val,cls){return '<div class="kpi '+(cls||"")+'"><b>'+val+'</b><span>'+label+'</span></div>'}
function svg(w,h,inner){return '<svg viewBox="0 0 '+w+' '+h+'" role="img" preserveAspectRatio="xMidYMid meet">'+inner+'</svg>'}
function axes(W,H,P,xl,yl){
  return '<line x1="'+P+'" y1="'+(H-P)+'" x2="'+(W-8)+'" y2="'+(H-P)+'" class="ax"/><line x1="'+P+'" y1="8" x2="'+P+'" y2="'+(H-P)+'" class="ax"/>'+
   '<text x="'+(W-8)+'" y="'+(H-P+16)+'" class="al" text-anchor="end">'+xl+'</text><text x="'+(P+4)+'" y="16" class="al">'+yl+'</text>';
}
/* ---------- 미션 공통 ---------- */
function Missions(root,list){
  this.root=root;this.list=list;this.done={};this.touched=false;
  var h="";list.forEach(function(m,i){h+='<li data-m="'+i+'"><span class="st">○</span> <b>미션 '+(i+1)+'</b> '+m.t+'<small>'+m.hint+'</small></li>'});
  root.innerHTML=h;
}
Missions.prototype.check=function(st){
  if(!this.touched)return;
  var self=this;
  this.list.forEach(function(m,i){
    if(!self.done[i]&&m.ok(st)){self.done[i]=true;var li=$('[data-m="'+i+'"]',self.root);li.classList.add("pass");li.querySelector(".st").textContent="✔";}
  });
};
Missions.prototype.count=function(){return Object.keys(this.done).length};

/* ---------- 장면 1: 마케팅팀 (α β ε) ---------- */
var MK={x:[5,6,7,8,9,10,11,12,13,14,15],noise:[1,-1,2,0,-2,1,-1,0,12,-1,1],holiday:8};
MK.y=MK.x.map(function(x,i){return 20+3*x+MK.noise[i]});
function mkCalc(a,b,inc){
  var e=[],sum=0,n=0,maxI=-1,maxV=-1;
  MK.x.forEach(function(x,i){
    var ei=MK.y[i]-(a+b*x);e.push(ei);
    if(!inc&&i===MK.holiday)return;
    sum+=Math.abs(ei);n++;
    if(Math.abs(ei)>maxV){maxV=Math.abs(ei);maxI=i}
  });
  return {e:e,mae:sum/n,maxI:maxI,maxV:maxV,pred:a+b*16};
}
function sceneMK(){
  var root=$("#mk"),A=$("#mk-a",root),B=$("#mk-b",root),H=$("#mk-h",root);
  var ms=new Missions($(".missions",root),[
    {t:"명절 달을 포함한 채로 평균 |ε|를 2.2 이하로 만들기",hint:"직선이 점들 한가운데를 지나도록 α와 β를 움직여요.",ok:function(s){return s.inc&&s.mae<=2.2}},
    {t:"β를 0으로 놓고(수평선) 평균 |ε|가 얼마나 커지는지 보기",hint:"기울기를 무시하면 어떤 α로도 오차가 크게 남아요.",ok:function(s){return s.b===0&&s.mae>=5}},
    {t:"명절 달을 빼도 β가 2.7~3.3이고 평균 |ε| 1.2 이하인지 확인하기",hint:"튀는 달 하나를 빼고도 결론(기울기 약 3)이 유지되나요?",ok:function(s){return !s.inc&&s.b>=2.7&&s.b<=3.3&&s.mae<=1.2}}
  ]);
  function draw(){
    var a=+A.value,b=+B.value,inc=H.checked,c=mkCalc(a,b,inc);
    $("#mk-av",root).textContent=a;$("#mk-bv",root).textContent=b;
    var g=c.mae<=2.2?"good":c.mae<=4?"mid":"bad";
    $(".kpis",root).innerHTML=tile("평균 |ε| (빗나간 크기)",fmt(c.mae,2),g)+tile("가장 크게 빗나간 달",(c.maxI+1)+"월 ("+fmt(c.maxV,1)+")",c.maxV>8?"bad":"mid")+
      tile("광고비 16일 때 예측 매출",fmt(c.pred,1),"")+tile("판정",g==="good"?"잘 맞음":g==="mid"?"보통":"많이 빗나감",g);
    var W=360,Hh=220,P=30;
    function sx(x){return P+(x-4)/(16-4)*(W-P-10)}function sy(y){return Hh-P-(y-20)/(80-20)*(Hh-P-10)}
    var pts="";MK.x.forEach(function(x,i){var off=!inc&&i===MK.holiday;pts+='<circle cx="'+sx(x)+'" cy="'+sy(MK.y[i])+'" r="5" class="'+(i===MK.holiday?"hol":"dot")+(off?" off":"")+'"/>'});
    var line='<line x1="'+sx(4)+'" y1="'+sy(a+b*4)+'" x2="'+sx(16)+'" y2="'+sy(a+b*16)+'" class="fit"/>';
    var best='<line x1="'+sx(4)+'" y1="'+sy(32)+'" x2="'+sx(16)+'" y2="'+sy(68)+'" class="ref"/>';
    $("#mk-g1",root).innerHTML=svg(W,Hh,'<defs><clipPath id="mkc"><rect x="'+P+'" y="8" width="'+(W-P-8)+'" height="'+(Hh-P-8)+'"/></clipPath></defs>'+axes(W,Hh,P,"광고비 x","매출 y")+'<g clip-path="url(#mkc)">'+best+line+'</g>'+pts);
    var bw=(W-P-10)/11,bars="",mid=(Hh-P)/2+14,mxe=Math.max(12,Math.max.apply(null,c.e.map(Math.abs))),k=(mid-34)/mxe;
    c.e.forEach(function(ei,i){var hgt=ei*k;var off=!inc&&i===MK.holiday;
      bars+='<rect x="'+(P+i*bw+2)+'" y="'+(hgt>0?mid-hgt:mid)+'" width="'+(bw-4)+'" height="'+Math.abs(hgt)+'" class="'+(ei>=0?"pos":"neg")+(off?" off":"")+'"/>'+'<text x="'+(P+i*bw+bw/2)+'" y="'+(Hh-P+14)+'" class="al" text-anchor="middle">'+(i+1)+'</text>'});
    $("#mk-g2",root).innerHTML=svg(W,Hh,'<line x1="'+P+'" y1="'+mid+'" x2="'+(W-8)+'" y2="'+mid+'" class="ax"/><text x="'+(P+4)+'" y="14" class="al">ε = 실제 − 예측 (월별, 가장 큰 크기 '+fmt(mxe,1)+')</text>'+bars);
    var t="";
    t+=say("doc",g==="good"?"verdict":"think",g==="good"?"직선이 점들 사이를 잘 지나가요. 이 정도면 '광고비 1당 매출 약 "+fmt(b,1)+"'이라고 말해도 되겠어요.":"아직 빗나간 몫(ε)이 커요. 직선이 점들의 한가운데를 지나는지 볼까요?");
    t+=say("asst","report","평균 |ε| = "+fmt(c.mae,2)+", 가장 크게 빗나간 달은 "+(c.maxI+1)+"월이에요.");
    t+=say("fly",inc&&c.maxI===MK.holiday?"point":"magnify",inc&&c.maxI===MK.holiday?"9월 ε가 혼자 튀어. 지우기 전에 9월에 무슨 일이 있었는지부터 봐(명절이었지).":"튀는 달을 빼고 봐도 β가 비슷한지, 그게 진짜 확인이야.");
    t+=say("robo",b>4?"coin":"happy",b>4?"삐빅! β를 더 올리면 매출이 쭉쭉 오를 거야!":"삐빅! 이번엔 천천히 맞춰 볼게.");
    $(".talk",root).innerHTML=t;
    ms.check({a:a,b:b,inc:inc,mae:c.mae});
    scoreAll();
  }
  [A,B,H].forEach(function(el){el.addEventListener("input",function(){ms.touched=true;draw()});el.addEventListener("change",function(){ms.touched=true;draw()})});
  root._ms=ms;draw();
}

/* ---------- 장면 2: 품질관리실 (κ) ---------- */
function kappa(po,pA,pB){var pe=pA*pB+(1-pA)*(1-pB);return {pe:pe,k:(po-pe)/(1-pe)}}
function sceneQC(){
  var root=$("#qc"),PA=$("#qc-pa",root),PB=$("#qc-pb",root),AG=$("#qc-ag",root);
  var seen={};
  var ms=new Missions($(".missions",root),[
    {t:"κ를 0.6 이상으로 만들기",hint:"두 검사원이 반반씩 합격을 준다면 일치 건수가 얼마나 필요할까요?",ok:function(s){return s.k>=0.6}},
    {t:"일치율 80% 이상인데 κ가 0.3보다 낮은 경우 찾기",hint:"두 사람이 거의 다 합격을 준다면, 우연히 맞는 몫이 얼마나 커질까요?",ok:function(s){return s.po>=0.8&&s.k<0.3}},
    {t:"합격 비율이 0.5일 때와 0.9일 때 모두 κ 0.6 이상 만들어 보기",hint:"합격 비율이 높을수록 κ 0.6을 넘기 위한 일치 건수가 늘어나요.",ok:function(s){return seen.a&&seen.b}}
  ]);
  function draw(){
    var pA=+PA.value,pB=+PB.value,po=+AG.value/100,c=kappa(po,pA,pB);
    $("#qc-pav",root).textContent=pA;$("#qc-pbv",root).textContent=pB;$("#qc-agv",root).textContent=AG.value;
    if(Math.abs(pA-0.5)<0.001&&Math.abs(pB-0.5)<0.001&&c.k>=0.6)seen.a=1;
    if(Math.abs(pA-0.9)<0.001&&Math.abs(pB-0.9)<0.001&&c.k>=0.6)seen.b=1;
    var g=c.k>=0.6?"good":c.k>=0.4?"mid":"bad";
    $(".kpis",root).innerHTML=tile("실제 일치율 p_o",fmt(po,2),"")+tile("우연 일치 p_e",fmt(c.pe,3),c.pe>0.7?"bad":"")+tile("카파 κ",fmt(c.k,3),g)+tile("판정",g==="good"?"기준이 잘 맞음":g==="mid"?"보통":"우연과 큰 차이 없음",g);
    var W=360,Hh=220,P=30,bh=Hh-P-20;
    var b1='<rect x="70" y="'+(Hh-P-po*bh)+'" width="70" height="'+(po*bh)+'" class="pos"/><rect x="180" y="'+(Hh-P-c.pe*bh)+'" width="70" height="'+(c.pe*bh)+'" class="neg"/>'+
      '<text x="105" y="'+(Hh-P+16)+'" class="al" text-anchor="middle">실제 p_o</text><text x="215" y="'+(Hh-P+16)+'" class="al" text-anchor="middle">우연 p_e</text>'+
      '<text x="105" y="'+(Hh-P-po*bh-6)+'" class="al" text-anchor="middle">'+fmt(po,2)+'</text><text x="215" y="'+(Hh-P-c.pe*bh-6)+'" class="al" text-anchor="middle">'+fmt(c.pe,2)+'</text>';
    $("#qc-g1",root).innerHTML=svg(W,Hh,axes(W,Hh,P,"","비율 (0~1)")+b1);
    function sx(v){return P+v*(W-P-10)}function sy(k){return Hh-P-((k+1)/2)*(Hh-P-10)}
    var path="";for(var v=0;v<=1.0001;v+=0.02){var kk=(v-c.pe)/(1-c.pe);path+=(v===0?"M":"L")+sx(v)+" "+sy(Math.max(-1,kk))+" ";}
    $("#qc-g2",root).innerHTML=svg(W,Hh,axes(W,Hh,P,"실제 일치율 p_o","κ (−1 ~ 1)")+'<line x1="'+P+'" y1="'+sy(0.6)+'" x2="'+(W-8)+'" y2="'+sy(0.6)+'" class="ref"/><text x="'+(W-10)+'" y="'+(sy(0.6)-4)+'" class="al" text-anchor="end">κ = 0.6</text><path d="'+path+'" class="fit" fill="none"/><circle cx="'+sx(po)+'" cy="'+sy(Math.max(-1,c.k))+'" r="6" class="hol"/>');
    var t="";
    t+=say("doc",g==="good"?"verdict":"think",g==="good"?"우연을 빼고도 잘 맞아요. 두 검사원의 기준이 비슷하다고 볼 수 있어요.":"일치율만 보면 좋아 보여도, 우연을 빼면 어떨까요? κ를 같이 봐요.");
    t+=say("asst","report","p_o = "+fmt(po,2)+", p_e = "+fmt(c.pe,2)+", κ = "+fmt(c.k,2)+"예요.");
    t+=say("fly",c.pe>0.7?"point":"coffee",c.pe>0.7?"둘 다 거의 다 합격을 주잖아. 동전 대신 '무조건 합격'이라고 해도 이만큼은 맞아.":"동전 던져 판정해도 p_e만큼은 맞아. 그걸 빼고 봐.");
    t+=say("robo",po>=0.8&&c.k<0.4?"coin":"happy",po>=0.8&&c.k<0.4?"삐빅! 일치율 "+Math.round(po*100)+"%! 완벽한 검사팀이야!":"삐빅! 카파부터 계산했어. 이번엔 안 서둘렀지?");
    $(".talk",root).innerHTML=t;
    ms.check({po:po,k:c.k});
    scoreAll();
  }
  [PA,PB,AG].forEach(function(el){el.addEventListener("input",function(){ms.touched=true;draw()})});
  root._ms=ms;draw();
}

/* ---------- 장면 3: 실험실 (λ ω) ---------- */
function sceneLAB(){
  var root=$("#lab"),F=$("#lab-f",root),M=$("#lab-m",root),hist=[];
  var ms=new Missions($(".missions",root),[
    {t:"공기 중에서 파장 λ를 1 m(±0.02 m)로 만들기",hint:"λ = v ÷ f. 공기 중 소리의 빠르기는 약 340 m/s예요.",ok:function(s){return s.v===340&&Math.abs(s.l-1)<=0.02}},
    {t:"같은 매질에서 진동수를 정확히 2배로 바꿔 λ가 절반이 되는 것 보기",hint:"어떤 진동수를 고른 뒤, 그 2배로 옮겨 보세요.",ok:function(){for(var i=0;i<hist.length;i++)for(var j=0;j<hist.length;j++){if(hist[i].v===hist[j].v&&hist[j].f===2*hist[i].f)return true}return false}},
    {t:"물속으로 바꿔도 λ = 1 m를 만들 수 있는지 확인하기",hint:"물속 소리는 약 1480 m/s로 훨씬 빨라요. 진동수를 얼마로 해야 할까요?",ok:function(s){return s.v===1480&&Math.abs(s.l-1)<=0.02}}
  ]);
  function draw(){
    var f=+F.value,v=+M.value,l=v/f,T=1000/f,w=2*Math.PI*f;
    $("#lab-fv",root).textContent=f;
    hist.push({f:f,v:v});if(hist.length>400)hist.shift();
    var g=Math.abs(l-1)<=0.02?"good":(l>0.5&&l<2)?"mid":"";
    $(".kpis",root).innerHTML=tile("파장 λ = v ÷ f",fmt(l,3)+" m",g)+tile("한 번 떨리는 시간",fmt(T,2)+" ms","")+tile("각속도 ω = 2πf",fmt(w,0)+" rad/s","")+tile("판정",g==="good"?"λ ≈ 1 m":"λ = "+fmt(l,2)+" m",g);
    var W=360,Hh=220,P=30,span=4,path="";
    function sx(x){return P+x/span*(W-P-10)}
    for(var i=0;i<=360;i++){var x=i/360*span;var y=Math.sin(2*Math.PI*x/l);path+=(i?"L":"M")+fmt(sx(x),1)+" "+fmt(110-y*55,1)+" ";}
    var mark=l<=span?'<line x1="'+sx(0.25*l)+'" y1="40" x2="'+sx(1.25*l)+'" y2="40" class="ref"/><text x="'+sx(0.75*l)+'" y="34" class="al" text-anchor="middle">λ = '+fmt(l,2)+' m</text>':'<text x="'+(W/2)+'" y="34" class="al" text-anchor="middle">λ가 4 m보다 길어요</text>';
    $("#lab-g1",root).innerHTML=svg(W,Hh,axes(W,Hh,P,"거리 0 ~ 4 m","")+'<path d="'+path+'" class="fit" fill="none"/>'+mark);
    function fx(fr){return P+(fr-50)/(2000-50)*(W-P-10)}function ly(L){return Hh-P-Math.min(L,8)/8*(Hh-P-10)}
    var c1="",c2="";for(var fr=50;fr<=2000;fr+=10){c1+=(fr===50?"M":"L")+fmt(fx(fr),1)+" "+fmt(ly(340/fr),1)+" ";c2+=(fr===50?"M":"L")+fmt(fx(fr),1)+" "+fmt(ly(1480/fr),1)+" ";}
    $("#lab-g2",root).innerHTML=svg(W,Hh,axes(W,Hh,P,"진동수 f (Hz)","")+'<text x="'+(W-10)+'" y="16" class="al" text-anchor="end">세로: 파장 λ (m, 8 m까지)</text>'+'<path d="'+c1+'" class="fit" fill="none"/><path d="'+c2+'" class="ref2" fill="none"/><text x="'+(fx(300)+6)+'" y="'+(ly(340/300)-6)+'" class="al">공기</text><text x="'+(fx(600)+6)+'" y="'+(ly(1480/600)-6)+'" class="al">물</text><circle cx="'+fx(f)+'" cy="'+ly(l)+'" r="6" class="hol"/>');
    var t="";
    t+=say("doc",g==="good"?"verdict":"think",g==="good"?"딱 1 m예요. λ = v ÷ f가 그대로 맞네요.":"진동수를 바꾸면 파장이 반대로 움직여요. 반비례를 눈으로 확인해 봐요.");
    t+=say("asst","report","f = "+f+" Hz, v = "+v+" m/s → λ = "+fmt(l,3)+" m, ω ≈ "+fmt(w,0)+" rad/s예요.");
    t+=say("fly",v===1480?"magnify":"coffee",v===1480?"물속은 소리가 4배 넘게 빨라. 같은 진동수면 파장도 그만큼 길어져.":"단위를 봐. m/s를 Hz로 나누면 m가 남아. 그래서 λ가 길이야.");
    t+=say("robo",f>=1500?"coin":"happy",f>=1500?"삐빅! 진동수를 올릴수록 파장도 커질 거야!":"삐빅! 진동수 2배면 파장은… 절반! 맞지?");
    $(".talk",root).innerHTML=t;
    ms.check({f:f,v:v,l:l});
    scoreAll();
  }
  [F,M].forEach(function(el){el.addEventListener("input",function(){ms.touched=true;draw()});el.addEventListener("change",function(){ms.touched=true;draw()})});
  root._ms=ms;draw();
}

/* ---------- 장면 4: 통계실 (μ σ) ---------- */
function sceneST(){
  var root=$("#st"),S=$$(".st-x",root),N1=$("#st-n1",root),PLUS=$("#st-plus",root);
  var plusSeen=false,lastSig=null;
  var ms=new Missions($(".missions",root),[
    {t:"표준편차 σ를 0으로 만들기",hint:"모든 값이 평균과 같으면 떨어진 거리가 모두 0이에요.",ok:function(s){return s.sig<1e-9}},
    {t:"평균 μ는 5로 두고 σ를 3 이상으로 만들기",hint:"평균이 같아도 퍼짐은 얼마든지 달라질 수 있어요(5부).",ok:function(s){return Math.abs(s.mu-5)<1e-9&&s.sig>=3}},
    {t:"'모두 +2'를 눌러도 σ가 그대로인지 확인하기",hint:"모든 값을 똑같이 옮기면 평균은 바뀌지만 퍼짐은?",ok:function(){return plusSeen}}
  ]);
  function stats(){
    var x=S.map(function(s){return +s.value}),n=x.length,mu=x.reduce(function(a,b){return a+b},0)/n;
    var ss=x.reduce(function(a,b){return a+(b-mu)*(b-mu)},0),dv=N1.checked?n-1:n,v=ss/dv;
    return {x:x,mu:mu,v:v,sig:Math.sqrt(v),ss:ss,far:Math.max.apply(null,x.map(function(b){return Math.abs(b-mu)}))};
  }
  function draw(){
    var s=stats();
    S.forEach(function(el,i){$("#st-v"+i,root).textContent=el.value});
    PLUS.disabled=s.x.some(function(v){return v>10});
    var g=s.sig<=1?"good":s.sig<=2.5?"mid":"bad";
    $(".kpis",root).innerHTML=tile("평균 μ",fmt(s.mu,2),"")+tile("분산 σ²"+(N1.checked?" (N−1)":""),fmt(s.v,2),"")+tile("표준편차 σ",fmt(s.sig,2),g)+tile("판정",g==="good"?"고르게 모임":g==="mid"?"보통으로 퍼짐":"넓게 퍼짐",g);
    var W=360,Hh=220,P=30;function sx(v){return P+v/12*(W-P-14)}
    var band='<rect x="'+sx(Math.max(0,s.mu-s.sig))+'" y="40" width="'+Math.max(0,sx(Math.min(12,s.mu+s.sig))-sx(Math.max(0,s.mu-s.sig)))+'" height="120" class="band"/>';
    var dots="";var cnt={};s.x.forEach(function(v){cnt[v]=(cnt[v]||0)+1;dots+='<circle cx="'+sx(v)+'" cy="'+(150-cnt[v]*18)+'" r="7" class="dot"/>'});
    var ticks="";for(var t0=0;t0<=12;t0+=2)ticks+='<text x="'+sx(t0)+'" y="'+(Hh-P+16)+'" class="al" text-anchor="middle">'+t0+'</text>';
    $("#st-g1",root).innerHTML=svg(W,Hh,axes(W,Hh,P,"","")+ticks+band+'<line x1="'+sx(s.mu)+'" y1="30" x2="'+sx(s.mu)+'" y2="'+(Hh-P)+'" class="mu"/><text x="'+sx(s.mu)+'" y="24" class="al" text-anchor="middle">μ = '+fmt(s.mu,2)+'</text>'+dots+'<text x="'+(W-10)+'" y="56" class="al" text-anchor="end">음영: μ ± σ</text>');
    var bw=(W-P-10)/5,bars="",mx=Math.max(1,Math.max.apply(null,s.x.map(function(v){return (v-s.mu)*(v-s.mu)})));
    s.x.forEach(function(v,i){var q=(v-s.mu)*(v-s.mu),hh=q/mx*(Hh-P-40);bars+='<rect x="'+(P+i*bw+6)+'" y="'+(Hh-P-hh)+'" width="'+(bw-12)+'" height="'+hh+'" class="pos"/><text x="'+(P+i*bw+bw/2)+'" y="'+(Hh-P-hh-5)+'" class="al" text-anchor="middle">'+fmt(q,1)+'</text><text x="'+(P+i*bw+bw/2)+'" y="'+(Hh-P+16)+'" class="al" text-anchor="middle">x'+(i+1)+'</text>'});
    $("#st-g2",root).innerHTML=svg(W,Hh,axes(W,Hh,P,"","(x − μ)²")+bars+'<text x="'+(W-10)+'" y="30" class="al" text-anchor="end">Σ = '+fmt(s.ss,1)+'</text>');
    var t="";
    t+=say("doc",g==="good"?"verdict":"think",g==="good"?"값들이 평균 가까이에 고르게 모여 있어요.":"평균은 "+fmt(s.mu,1)+"이지만 값들이 꽤 퍼져 있어요. 평균만 보고 판단하면 안 되겠죠?");
    t+=say("sia","explain","σ² = Σ(x − μ)² ÷ "+(N1.checked?"(N − 1)":"N")+" = "+fmt(s.ss,1)+" ÷ "+(N1.checked?4:5)+" = "+fmt(s.v,2)+", σ = "+fmt(s.sig,2)+"예요.");
    t+=say("fly","magnify",N1.checked?"표본으로 볼 땐 N − 1로 나눠서 σ가 조금 커져. 4부의 자유도 ν 기억나지?":"평균에서 가장 멀리 떨어진 값은 "+fmt(s.far,1)+"만큼 떨어져 있어. σ는 그보다 작지?");
    t+=say("robo",s.sig>=3?"coin":"happy",s.sig>=3?"삐빅! 평균이 같으니까 두 자료는 똑같은 거야!":"삐빅! σ²랑 σ, 이번엔 안 헷갈렸어!");
    $(".talk",root).innerHTML=t;
    if(lastSig!==null&&root._plus){if(Math.abs(lastSig-s.sig)<1e-9)plusSeen=true;root._plus=false;}
    lastSig=s.sig;
    ms.check({mu:s.mu,sig:s.sig});
    scoreAll();
  }
  S.concat([N1]).forEach(function(el){el.addEventListener("input",function(){ms.touched=true;draw()});el.addEventListener("change",function(){ms.touched=true;draw()})});
  PLUS.addEventListener("click",function(){ms.touched=true;var before=stats().sig;lastSig=before;root._plus=true;S.forEach(function(el){el.value=Math.min(12,+el.value+2)});draw()});
  root._ms=ms;draw();
}

/* ---------- 탭·전체 점수 ---------- */
var IDS=["mk","qc","lab","st"];
function scoreAll(){
  var n=0;IDS.forEach(function(id){var r=document.getElementById(id);if(r&&r._ms)n+=r._ms.count()});
  var el=$("#total");if(el)el.textContent="미션 "+n+" / 12 통과";
}
function show(id){
  IDS.forEach(function(k){$("#"+k).hidden=(k!==id);var b=$('[data-tab="'+k+'"]');b.classList.toggle("on",k===id);b.setAttribute("aria-selected",k===id?"true":"false")});
}
$$("[data-tab]").forEach(function(b){b.addEventListener("click",function(){show(b.dataset.tab);try{history.replaceState(null,"","#"+b.dataset.tab)}catch(e){}})});
sceneMK();sceneQC();sceneLAB();sceneST();
var h=(location.hash||"").replace("#","");show(IDS.indexOf(h)>=0?h:"mk");
window.__practice={mkCalc:mkCalc,kappa:kappa};
})();
