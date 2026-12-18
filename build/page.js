(function(){
"use strict";
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
/* 휴대폰에서는 분야별 뜻·단계 대화를 접어서 시작 (눌러서 펼침) */
if(window.matchMedia&&window.matchMedia("(max-width:560px)").matches){
  $$("details.fold").forEach(function(d){d.open=false});
}
/* 확인 퀴즈 */
$$(".quiz .q").forEach(function(q){
  $$(".opts button",q).forEach(function(b){
    b.addEventListener("click",function(){
      if(q.classList.contains("answered"))return;
      q.classList.add("answered");
      $$(".opts button",q).forEach(function(x){if(x.dataset.ok==="1")x.classList.add("ok")});
      if(b.dataset.ok!=="1")b.classList.add("no");
    });
  });
});
/* 감별 연습 */
$$(".sorter").forEach(function(so){
  var its=$$(".so-it",so),sc=so.querySelector(".so-score");
  its.forEach(function(it){
    $$(".so-b button",it).forEach(function(b){
      b.addEventListener("click",function(){
        if(it.classList.contains("done"))return;
        it.classList.add("done");
        $$(".so-b button",it).forEach(function(x){if(x.dataset.ok==="1")x.classList.add("ok")});
        if(b.dataset.ok!=="1")b.classList.add("no");else it.classList.add("right");
        var d=$$(".so-it.done",so).length,r=$$(".so-it.right",so).length;
        sc.textContent=its.length+"문장 중 "+d+"개 풀었어요 · 맞힌 문장 "+r+"개";
      });
    });
  });
});
/* 수식 한 줄 읽기 */
function speak(t){
  try{
    if(!window.speechSynthesis)return false;
    window.speechSynthesis.cancel();
    var u=new SpeechSynthesisUtterance(t);u.lang="ko-KR";u.rate=.9;window.speechSynthesis.speak(u);return true;
  }catch(err){return false}
}
$$(".readbox").forEach(function(box){
  var toks=$$(".rt",box),full=box.querySelector(".rb-full");
  toks.forEach(function(t){t.addEventListener("click",function(){t.classList.toggle("on");if(t.classList.contains("on"))speak(t.dataset.r)})});
  box.querySelector(".rb-play").addEventListener("click",function(){
    toks.forEach(function(t){t.classList.remove("on")});full.hidden=true;
    var i=0;
    function step(){
      if(i>=toks.length){full.hidden=false;return}
      toks[i].classList.add("on");i++;
      if(reduce)step();else setTimeout(step,550);
    }
    step();
  });
  var sb=box.querySelector(".rb-say");
  sb.addEventListener("click",function(){
    full.hidden=false;
    if(!speak(sb.dataset.full)){sb.textContent="이 브라우저는 소리 읽기를 지원하지 않아요";sb.disabled=true}
  });
});
/* 24자 표 */
$$(".gl-table").forEach(function(tb){
  var info=tb.querySelector(".gl-info"),pre=tb.dataset.pre||"";
  $$(".gl-cell",tb).forEach(function(c){
    c.addEventListener("click",function(){
      $$(".gl-cell",tb).forEach(function(x){x.classList.remove("on")});c.classList.add("on");
      var d=c.dataset,p=+d.part;
      var pub=(tb.dataset.pub||"").split(",");var link=(pub.indexOf(String(p))>=0)?' <a href="'+pre+'parts/part'+("0"+p).slice(-2)+'.html">'+p+'부에서 자세히</a>':' ('+p+'부에서 다룰 예정)';
      var lat=d.latin?' · 대문자는 영문 '+d.latin+'와 같은 모양':'';
      info.innerHTML='<b class="big">'+d.up+' '+d.lo+'</b><b>'+d.ko+'</b> · 영어 <code>'+d.en+'</code> · 영어권 소리 “'+d.say+'”<br>대표 뜻: '+d.rep+lat+'.'+link;
      speak(d.ko);
    });
  });
});
/* 대문자 14 */
$$(".flow [data-lt]").forEach(function(b){
  b.addEventListener("click",function(){
    var v=b.closest(".viewer");
    $$(".flow button",v).forEach(function(x){x.classList.remove("on")});b.classList.add("on");
    v.querySelector(".lt-grid").setAttribute("data-mode",b.dataset.lt);
  });
});
/* 쪽지시험 */
$$("section.exam").forEach(function(ex){
  var qs=$$(".q",ex),score=ex.querySelector(".score"),need=+ex.dataset.pass;
  ex.querySelector(".ex-grade").addEventListener("click",function(){
    var ok=0,blank=0;
    qs.forEach(function(q){
      var a=q.dataset.a,sel=q.querySelector("input:checked");
      $$("label",q).forEach(function(l){l.classList.remove("ok","no")});
      $$("input",q).forEach(function(i){if(i.value===a)i.parentNode.classList.add("ok")});
      if(!sel){blank++;return}
      if(sel.value===a)ok++;else sel.parentNode.classList.add("no");
    });
    ex.classList.add("graded");ex.classList.toggle("pass",ok>=need);ex.classList.toggle("fail",ok<need);
    score.textContent=qs.length+"문제 중 "+ok+"개 정답"+(blank?" (안 푼 문제 "+blank+"개)":"")+(ok>=need?" — 합격!":" — 해설을 보고 다시 도전해요");
  });
  ex.querySelector(".ex-reset").addEventListener("click",function(){
    $$("input",ex).forEach(function(i){i.checked=false});
    $$("label",ex).forEach(function(l){l.classList.remove("ok","no")});
    ex.classList.remove("graded","pass","fail");score.textContent="";
  });
});
})();
