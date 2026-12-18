"""주판봇의 그리스 문자 특강 — 페이지 조립기.

사용:  python3 build/build.py
  build/parts/pNN.py 의 PART 자료로 parts/partNN.html 을, 목차 index.html 을 만든다.
  문구는 parts 파일에만 적고, 이 파일은 모양만 맡는다.
"""
import html, importlib.util, json, os, glob, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "build")
SITE = "https://adminmrobo.github.io/greek_letters_lab/"
SERIES = "주판봇의 그리스 문자 특강"
SKILL = "ai-lab-explainer-plain 1.6"
TODAY = "2026-12-18"
VERSION = "1.0"


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


L = load(os.path.join(B, "letters.py"), "letters")
CSS = open(os.path.join(B, "base.css"), encoding="utf-8").read() + open(os.path.join(B, "extra.css"), encoding="utf-8").read()
JS = open(os.path.join(B, "page.js"), encoding="utf-8").read()
PXFIX = ('<!-- px-fix v1 --><style id="px-fix">img{image-rendering:auto!important}</style><script id="px-fix-js">(function(){var R=window.ResizeObserver;function f(i){var n=i.naturalWidth,w=i.getBoundingClientRect().width;if(!n||!w)return;var s=w*(window.devicePixelRatio||1)/n;i.style.setProperty("image-rendering",s>=1.95?"pixelated":"auto","important")}var ro=R?new R(function(es){es.forEach(function(e){f(e.target)})}):null;function a(i){if(i.__px)return;i.__px=1;i.addEventListener("load",function(){f(i)});if(ro)ro.observe(i);f(i)}function all(r){(r||document).querySelectorAll&&(r||document).querySelectorAll("img").forEach(a)}function go(){all();if(window.MutationObserver)new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType!==1)return;if(n.tagName==="IMG")a(n);else all(n)})})}).observe(document.documentElement,{childList:true,subtree:true});window.addEventListener("resize",function(){document.querySelectorAll("img").forEach(f)})}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script><!-- /px-fix -->')

NAMES = {"doc": "박사", "asst": "조수 하루", "fly": "초파리 연구원", "robo": "주판봇", "sia": "인턴 시아", "moa": "인턴 모아", "x1": "X1 선배", "x2": "X2 선배", "x3": "X3 선배"}
DEF = {"doc": "front", "asst": "smile", "fly": "clip", "robo": "smile", "sia": "smile", "moa": "smile", "x1": "hint", "x2": "hint", "x3": "hint"}
CHAR_DIR = os.path.join(ROOT, "assets", "chars")
PUBLISHED = {0, 1, 2, 3, 4, 5, 6, 7}
DEFAULT_CAST = [
    ("robo", "smile", "주판봇", "오늘의 강사. 설명은 빠르고 자신만만하지만, 가끔 너무 서둘러요."),
    ("asst", "smile", "조수 하루", "공학·물리 쪽 뜻을 묻는 역할. 수식 상자의 질문도 하루가 맡아요."),
    ("sia", "smile", "인턴 시아", "통계·경제 쪽 뜻을 묻는 역할. 정리를 잘해요."),
    ("moa", "smile", "인턴 모아", "헷갈리는 모양을 짚는 역할. 막간 이야기 뒤로 닮은 글자 찾기에 자신이 붙었어요."),
    ("doc", "front", "박사", "뒤에서 듣는 참관인. 설명이 빠르면 멈추고, 결과를 확인하는 질문을 던져요."),
    ("fly", "clip", "초파리 연구원", "의심 담당. \"그거 정말이야?\"를 입에 달고 살아요."),
]   # 공개된 부


_PAT = [1, 2, 0, 2, 1, 0, 0, 2, 1, 1, 0, 2]   # 정답 자리를 고르게 돌리는 순서
_QN = [0]


def shuffled(q_text, opts, a):
    """정답 자리를 페이지 안에서 고르게 돌려 보기를 다시 놓는다(빌드마다 같음). 새 보기와 새 정답 번호를 돌려준다."""
    n = len(opts)
    t = _PAT[_QN[0] % len(_PAT)] % n
    _QN[0] += 1
    rest = [o for i, o in enumerate(opts) if i != a]
    out = rest[:t] + [opts[a]] + rest[t:]
    return out, t


def e(s):
    return html.escape(str(s), quote=True)


def spr(pre, who, mood, big=False):
    name = f"{who}_{mood}.webp"
    if not os.path.exists(os.path.join(CHAR_DIR, "192/" if big else "", name)):
        raise SystemExit(f"캐릭터 그림 없음: {name}")
    return f"{pre}assets/chars/{'192/' if big else ''}{name}"


def say(pre, who, mood, text, small=False):
    # text 는 parts 파일에서 온 믿을 수 있는 문구 (sup 등 태그 허용)
    return (f'<div class="say" data-who="{who}"><img class="who" src="{spr(pre, who, mood)}" alt="{e(NAMES[who])}" '
            f'width="96" height="96" loading="lazy"><div class="bub"><div class="name">{e(NAMES[who])}</div><p>{text}</p></div></div>')


def talk(pre, lines):
    return '<div class="talk">' + "".join(say(pre, *x) for x in lines) + "</div>"


def head(pre, title, desc, url, extra=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="ahnboat:skill" content="{SKILL}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans+KR:wght@400;500;700&family=Noto+Serif:ital,wght@1,400;0,700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
{PXFIX}
<meta name="citation_title" content="{e(title)}">
<meta name="dc.title" content="{e(title)}">
<meta name="dc.date" content="{TODAY}">
<meta name="dc.language" content="ko">
<meta name="dc.type" content="InteractiveResource">
<meta name="citation_author" content="안상선">
<meta name="dcterms.isPartOf" content="{SERIES}">
{extra}
</head>
<body>
"""


def nav(pre, current):
    links = [f'<a href="{pre}index.html"{" class=on" if current == "index" else ""}>목차</a>']
    for p in L.PARTS:
        n = p["n"]
        if n in PUBLISHED:
            cls = ' class="on"' if current == n else ""
            links.append(f'<a href="{pre}parts/part{n:02d}.html"{cls}>{n}부</a>')
        else:
            links.append(f'<a class="soon" aria-disabled="true" title="준비 중">{n}부</a>')
    links.append(f'<a href="{pre}practice/index.html"{" class=on" if current == "practice" else ""}>연습장</a>')
    return (f'<nav class="top" aria-label="목차"><div class="wrap"><a class="brand" href="{pre}index.html">주판봇의 <b>그리스 문자</b> <span>특강</span></a>'
            f'<div class="links">{"".join(links)}</div></div></nav>\n')


def cover(pre, letters, lineup):
    floats = "".join(f'<i style="--x:{x}%;--y:{y}%;--s:{s}">{e(g)}</i>' for g, x, y, s in letters)
    imgs = "".join(f'<img src="{spr(pre, w, m, True)}" alt=""{" class=sm" if w == "fly" else ""}>' for w, m in lineup)
    return (f'<figure class="cover gl" aria-hidden="true"><div class="lineup"><div class="glyphs">{floats}</div>'
            f'{imgs}</div></figure>')


# 표지 그림 위에 얹는 그리스 문자: (글자, 가로 %, 세로 %, 크기(cqw))
LAT = [x["up"] for x in L.LETTERS if x["latin"]]
DIF = [x["up"] for x in L.LETTERS if not x["latin"]]
_cx = [24.6, 29.9, 35.1, 40.3, 45.4, 50.4, 55.3, 60.0]
_cy = [32.2, 43.1, 53.7]
GRID = [(c, r) for r in range(3) for c in range(8)]
COVERS = {
    "index": dict(img="cover_index.webp", alt="밝은 특강실에서 주판봇이 주판을 들고 강의하고, 하루·시아·모아가 책상에서 듣고, 뒤에서 박사와 초파리 연구원이 지켜보는 픽셀아트. 공중에 빈 카드가 떠 있다.",
                  glyphs=[("α", 9.5, 16.7, 3.0), ("β", 32.0, 20.0, 2.4), ("γ", 38.3, 16.3, 2.4), ("Δ", 43.8, 7.6, 2.4), ("λ", 49.8, 17.0, 2.8),
                          ("μ", 50.6, 5.8, 2.2), ("Σ", 61.4, 11.1, 3.4), ("π", 69.8, 18.9, 2.2), ("σ", 71.6, 7.4, 2.2), ("φ", 75.8, 14.2, 2.4),
                          ("ψ", 81.9, 17.2, 2.4), ("Ω", 95.0, 15.0, 2.6)]),
    0: dict(img="cover_part00.webp", alt="주판봇이 빈 타일 24개(회색 14개, 파랑 10개)가 있는 큰 표 옆에 서 있고, 박사가 지휘봉으로 가리키며, 하루·시아·모아가 표를 바라보는 픽셀아트.",
            glyphs=[(g, _cx[c], _cy[r] - (1.6 if (r == 2 and c >= 6) else 0), 2.6) for g, (c, r) in zip(LAT + DIF, GRID)]),
    2: dict(img="cover_part02.webp", alt="긴 책상의 네 실험대 앞에서 시아는 직선 위아래의 구슬 하나를 주머니에 넣고, 모아는 스프링 위 장난감 자동차의 흔들림을 보고, 하루는 열기가 오르는 모터를 재고, 주판봇은 동전을 던지는 픽셀아트. 실험대 뒤에 큰 빈 타일 네 개가 서 있다.",
            glyphs=[("ε", 21.3, 43.9, 6.5), ("ζ", 40.8, 43.9, 6.5), ("η", 60.0, 43.9, 6.5), ("θ", 80.1, 43.9, 6.5)]),
    3: dict(img="cover_part03.webp", alt="공중에 뜬 큰 빈 타일에서 빛줄기 네 갈래가 카드를 비교하는 주판봇, 소리굽쇠를 든 하루, 전화와 모래시계 앞의 시아, 현미경을 보는 모아에게 이어지는 픽셀아트.",
            glyphs=[("λ", 49.3, 19.6, 10)]),
    4: dict(img="cover_part04.webp", alt="벽의 빈 타일 넷 가운데 쌍둥이처럼 닮은 두 개를 모아가 큰 돋보기로 비추고, 하루는 원판 둘레를 줄자로 재고, 시아는 주사위를 굴리고, 주판봇은 원판 수레를 미는 픽셀아트.",
            glyphs=[("ν", 40.3, 22.2, 5), ("ξ", 50.3, 22.2, 5), ("ο", 58.6, 22.2, 5), ("π", 67.8, 22.2, 5)]),
    5: dict(img="cover_part05.webp", alt="주판봇은 문 경첩 쪽을 밀며 낑낑대고 하루는 손잡이 쪽을 가리키며, 시아는 점수 카드를 한 줄로 고르게·흩어지게 놓고, 모아는 같은 크기의 금속 블록을 저울에 다는 픽셀아트.",
            glyphs=[("ρ", 12.8, 15.6, 5), ("σ", 22.2, 15.6, 5), ("τ", 31.3, 15.6, 5), ("υ", 40.5, 15.6, 5)]),
    6: dict(img="cover_part06.webp", alt="모아가 장난감 삼지창을 높이 들고, 하루는 타이어 공기압을 재고, 시아는 동전을 던지고, 주판봇은 선풍기를 돌리며, 책상 위에 소라껍데기 나선이 놓인 픽셀아트.",
            glyphs=[("φ", 15.6, 14.2, 5.5), ("χ", 26.1, 14.2, 5.5), ("ψ", 36.4, 14.2, 5.5), ("ω", 46.8, 14.2, 5.5)]),
    7: dict(img="cover_part07.webp", alt="하루·시아·모아가 리본 묶은 수료증을 들고 웃고, 학사모를 쓴 주판봇이 주판을 들고, 박사가 박수를 치며 초파리 연구원이 색종이를 뿌리는 수료식 픽셀아트.",
            glyphs=[("α", 15.6, 14.2, 5.5), ("Σ", 26.1, 14.2, 5.5), ("π", 36.4, 14.2, 5.5), ("ω", 46.8, 14.2, 5.5), ("α … ω", 30.6, 32.8, 4)]),
    1: dict(img="cover_part01.webp", alt="책상 위의 커다란 돌 타일 네 개 앞에서 하루는 기울어진 블록, 시아는 직선 그래프 카드, 모아는 빛을 나누는 프리즘을 들고 있고, 주판봇이 첫 타일을 두드리는 픽셀아트.",
            glyphs=[("α", 32.4, 78.0, 9), ("β", 49.2, 78.0, 9), ("γ", 66.6, 78.0, 9), ("δ", 84.0, 78.0, 9)]),
}


def cover_img(pre, key):
    c = COVERS[key]
    gl = "".join(f'<i style="left:{x}%;top:{y}%;--fs:{fs}">{e(g)}</i>' for g, x, y, fs in c["glyphs"])
    return (f'<figure class="cover has-art gimg"><img class="art" src="{pre}assets/img/{c["img"]}" alt="{e(c["alt"])}" width="1600" height="900" fetchpriority="high">'
            f'<div class="ov" aria-hidden="true">{gl}</div></figure>')


def _hat(s):
    import re
    s = re.sub(r'(data-[a-z]+="[^"]*)', lambda m: m.group(1).replace("\u0302", ""), s)  # 속성 값에서는 모자만 지움
    return re.sub(r'([A-Za-zα-ωΑ-Ω])\u0302', r'<span class="hat">\1</span>', s)


def footer():
    return """<footer>
  <div class="wrap">
    <p>글 · 안상선 (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">https://adminmrobo.github.io/who_am_i/who_am_i.html</a>) · (주)M-Robo 대표</p>
    <p>출발점은 @eeanimation의 인포그래픽 「Greek Letters in STEM」이며, 설명·예시·연습 문제는 새로 만들었습니다. 그림 속 뜻은 분야의 관례이고, 같은 기호라도 문서마다 다를 수 있어요.</p>
    <p>캐릭터 이름·설정·그림 © 안상선. 광고비·매출·부품 숫자는 연습용 예시값입니다. 주판봇의 대사는 캐릭터 연출이며 투자·경영 권고가 아닙니다.</p>
  </div>
</footer>
"""


# ---------- 지식 색인 ----------
def kg_blocks(page, title, number, about, nodes, edges):
    N = []
    for nid, typ, ko, en, anchor, definition in nodes:
        N.append({"id": nid, "type": typ, "label": {"ko": ko, "en": en}, "page": page, "anchor": anchor, "level": 2,
                  "status": "known", "confidence": "medium", "coverage": "explained", "domain": ["math", "stats", "engineering"],
                  "match": [], "definition": {"ko": definition}})
    tops = [("lab:topic/mathematical-notation", "수학 기호", "Mathematical notation")]
    for tid, ko, en in tops:
        N.append({"id": tid, "type": "Topic", "label": {"ko": ko, "en": en}, "page": page, "anchor": "#kg", "level": 1,
                  "status": "known", "confidence": "medium"})
    E = [{"s": s, "p": p, "o": o, "anchor": "#kg", "confidence": "medium"} for s, p, o in edges]
    have = {x["s"] for x in E if x["p"] == "lab:broader"}
    for n in nodes:
        if n[0] not in have:
            E.append({"s": n[0], "p": "lab:broader", "o": "lab:topic/mathematical-notation", "anchor": n[4], "confidence": "medium"})
    raw = {"version": "1.0", "page": page, "nodes": N, "edges": E}
    meta = {"title": title, "number": number, "series": SERIES, "date": TODAY, "version": VERSION,
            "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
            "about": [n[0] for n in nodes[:5]], "basedOn": [], "educationalLevel": "입문", "license": "",
            "url": SITE + page, "registry": "KG_00_registry 0.3", "seeAlso": "",
            "suggestedCitation": f"안상선 (2026). {title}. {SERIES}."}
    refs = [{"id": "eeanimation-greek-stem", "type": "graphic", "title": "Greek Letters in STEM — Common symbols and their meanings",
             "author": [{"literal": "@eeanimation"}], "note": "SNS 인포그래픽(게시일 미확인)",
             "lab": {"verified": {"title": True, "author": True}}}]
    dump = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section class="kgx kgx-sec" id="kg"><div class="kgx-wrap">
<h2>지식 색인 — 이 페이지에서 찾아보기</h2>
<p class="kgx-sub">이 페이지에 나온 기호, 용어, 방법을 한곳에 모았어요. 검색하고, 항목을 눌러 이웃 관계를 보고, "설명 보러 가기"로 본문에 돌아갑니다.</p>
<div id="kg-mount"></div>
</div></section>
<section class="kgx kgx-sec" id="export"><div class="kgx-wrap">
<h2>온톨로지·서지 꾸러미 — 이 페이지의 지식을 가져가기</h2>
<p class="kgx-sub">지식 색인을 출처와 함께 파일로 내려받아요. Zotero(BibTeX·RIS), Protégé(Turtle), Neo4j·Gephi(CSV), 여러 페이지 합치기(kg.json)에 씁니다.</p>
<div id="export-mount"></div>
</div></section>
<script type="application/json" id="kg-raw">{dump(raw)}</script>
<script type="application/json" id="refs-csl">{dump(refs)}</script>
<script type="application/json" id="page-meta">{dump(meta)}</script>
"""


# ---------- 위젯 ----------
def table24(pre, interactive=True):
    rows = []
    for x in L.LETTERS:
        part = f'{x["part"]}부'
        rows.append(f'<button type="button" class="gl-cell{" lat" if x["latin"] else ""}" data-no="{x["no"]}" '
                    f'data-up="{e(x["up"])}" data-lo="{e(x["lo"])}" data-ko="{e(x["ko"])}" data-en="{e(x["en"])}" '
                    f'data-say="{e(x["say"])}" data-rep="{e(x["rep"])}" data-part="{x["part"]}" data-latin="{e(x["latin"])}">'
                    f'<span class="no">{x["no"]}</span><span class="g"><span class="u">{e(x["up"])}</span><span class="l">{e(x["lo"])}</span></span>'
                    f'<span class="k">{e(x["ko"])}</span><span class="pt">{part}</span></button>')
    return (f'<div class="viewer gl-table" data-pre="{pre}" data-pub="{",".join(str(x) for x in sorted(PUBLISHED))}"><div class="gl-grid">{"".join(rows)}</div>'
            f'<div class="caption gl-info" aria-live="polite">글자를 눌러 보세요. 이름, 영어 이름, 영어권 소리, 대표 뜻이 여기에 나와요.</div></div>')


def latin14():
    cells = []
    for x in L.LETTERS:
        cells.append(f'<span class="lt{" same" if x["latin"] else ""}"><b>{e(x["up"])}</b><small>{e(x["latin"]) if x["latin"] else "—"}</small></span>')
    return ('<div class="viewer"><div class="flow"><button type="button" class="on" data-lt="all">24자 모두</button>'
            '<button type="button" data-lt="same">영문자와 같은 14자</button><button type="button" data-lt="diff">모양이 다른 10자</button></div>'
            f'<div class="lt-grid" data-mode="all">{"".join(cells)}</div>'
            '<div class="caption">아래 작은 글자는 모양이 같은 영문 대문자예요. 같은 모양이면 문맥으로만 구별돼요.</div></div>')


def samename(rows):
    trs = "".join(f'<tr><td class="gg">{e(a)} · {e(b)}</td><td>{e(k)}</td><td><code>{e(en)}</code></td><td>{e(tip)}</td></tr>' for a, b, k, en, tip in rows)
    return f'<div class="tblwrap"><table class="mini"><tr><th>글자</th><th>한글 이름</th><th>영어 이름</th><th>구별하는 법</th></tr>{trs}</table></div>'


def readstrip(tokens):
    toks = "".join(f'<button type="button" class="rt" data-r="{e(r)}"><span class="sym">{e(t)}</span><span class="rd">{e(r)}</span></button>' for t, r in tokens)
    full = " ".join(r for _, r in tokens)
    return (f'<div class="readbox"><div class="rb-h">수식 한 줄 소리 내어 읽기 <span>— 기호를 하나씩 눌러 보거나 ▶를 누르세요</span></div>'
            f'<div class="rtoks">{toks}</div><div class="rb-c"><button type="button" class="bt primary rb-play">▶ 차례로 읽기</button>'
            f'<button type="button" class="bt rb-say" data-full="{e(full)}">🔊 소리로 듣기</button><span class="rb-full" hidden>“{e(full)}”</span></div></div>')


# ---------- 부 페이지 ----------
def step_html(pre, s, idx, total, P, extras):
    sid = s["id"]
    out = [f'<article class="card level" id="{sid}">']
    if s.get("up"):
        h = f'<span class="bigg">{e(s["up"])} <i>{e(s["lo"])}</i></span><div><h3>{e(s["ko"])} <small>{e(s["en"])}</small></h3><span class="cmd">{e(s["tag"])}</span></div>'
    else:
        h = f'<div><h3>{e(s["heading"])}</h3><span class="cmd">{e(s["tag"])}</span></div>'
    out.append(f'<div class="ch">{h}<span class="cnum">단계 {idx}/{total}</span></div><div class="cbody">')
    if s.get("say"):
        out.append(f'<p class="sayline">읽는 법: <b>{e(s["ko"])}</b> · 영어 <code>{e(s["en"])}</code> · 영어권 소리 “{e(s["say"])}”</p>')
    out.append('<div class="rhythm">'
               f'<div class="box sit"><h4>① 상황</h4><p>{e(s["sit"])}</p></div>'
               f'<div class="box pri"><h4>② 말로 푼 원리</h4><p>{e(s["principle"])}</p></div></div>')
    if s.get("mini"):
        t, rows = s["mini"]
        trs = "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>" for a, b in rows)
        out.append(f'<div class="box review30"><h4>⏱ {e(t)}</h4><div class="tblwrap"><table class="mini">{trs}</table></div></div>')
    if s.get("shape"):
        sh = s["shape"]
        conf = "".join(f'<li><b class="gg">{e(c)}</b> {e(t)}</li>' for c, t in sh["confuse"])
        out.append('<div class="shapebox"><div class="glyph-pair">'
                   f'<figure><b>{e(s["up"])}</b><figcaption>대문자</figcaption></figure><figure><b>{e(s["lo"])}</b><figcaption>소문자</figcaption></figure></div>'
                   f'<div><h4>③ 모양 — 모아가 짚어요</h4><p>{e(sh["up"])}</p><p>{e(sh["lo"])}</p><p class="cf">헷갈리는 짝</p><ul>{conf}</ul></div></div>')
    if s.get("meanings"):
        rows = "".join(f'<tr><td><img src="{spr(pre, w, DEF[w])}" alt="" class="mini-who">{e(NAMES[w].split()[-1])}</td><td>{e(f)}</td><td>{m}</td><td class="ex">{ex}</td></tr>'
                       for w, f, m, ex in s["meanings"])
        out.append(f'<details class="fold" open><summary class="h4">{e(s.get("mtitle", "④ 분야별 뜻 — 같은 기호, 다른 뜻"))} <span class="fh">({len(s["meanings"])}가지 · 눌러서 펼치기)</span></summary><div class="tblwrap"><table class="mini mean"><tr>{"".join(f"<th>{e(h)}</th>" for h in s.get("mhead", ("질문한 사람", "분야", "뜻", "예")))}</tr>{rows}</table></div></details>')
    w = s.get("widget")
    if w == "table24":
        out.append(table24(pre))
    elif w == "latin14":
        out.append(latin14())
    elif w == "sorter":
        so = s["sorter"]
        items = []
        for k, (txt, ans, why) in enumerate(so["items"]):
            btns = "".join(f'<button type="button" data-ok="{1 if ci == ans else 0}">{e(c)}</button>' for ci, c in enumerate(so["choices"]))
            items.append(f'<li class="so-it"><p>{k+1}. {e(txt)}</p><div class="so-b">{btns}</div><div class="so-why">{e(why)}</div></li>')
        out.append(f'<div class="sorter"><h4>🧩 {e(so["title"])}</h4><ol>{"".join(items)}</ol><div class="so-score" aria-live="polite"></div></div>')
    elif w == "lookalike":
        cells = "".join(f'<figure class="lk"><b>{e(g)}</b><figcaption><strong>{e(nm)}</strong><br>{e(tip)}</figcaption></figure>' for g, nm, tip in s["lookalike"])
        out.append(f'<h4 class="h4">⑤ 닮은꼴 한 줄 비교 — 크게 놓고 보기</h4><div class="lk-row">{cells}</div>')
    elif w == "samename":
        out.append(samename(extras["SAMENAME"]))
    if s.get("bridge"):
        bt, bb = s["bridge"]
        out.append(f'<div class="bridge"><b>🔀 {e(bt)}</b> {e(bb)}</div>')
    if s.get("why") or s.get("math"):
        out.append('<div class="two">')
        if s.get("why"):
            y = s["why"]
            out.append(f'<div class="why"><h4>왜 이 기호를 쓰나</h4><ol><li>{e(y["problem"])}</li><li>{e(y["limit"])}</li><li>{e(y["fix"])}</li></ol><p class="easy">{e(y["easy"])}</p></div>')
        if s.get("math"):
            m = s["math"]
            prt = "".join(f'<tr><td class="gg">{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in m["parts"])
            calc = "<br>".join(e(c) for c in m["calc"])
            out.append('<div class="mathbox"><h4>수학 수식을 어려워하는 조수가 대신 물어봅니다</h4>'
                       + say(pre, "asst", "shock", e(m["q"]))
                       + f'<p><b>학교 수학으로 보면:</b> {e(m["school"])}</p>'
                       + f'<table><tr><th>기호·조각</th><th>읽기</th><th>뜻</th></tr>{prt}</table>'
                       + f'<p><b>숫자로 한 번 해 보기</b></p><div class="calc">{calc}</div><p>{e(m["calc_note"])}</p>'
                       + say(pre, "asst", "spark", e(m["comment"])) + '</div>')
        out.append('</div>')
    if s.get("read"):
        out.append(readstrip(s["read"]))
    out.append('<details class="fold" open><summary class="h4">단계 대화 <span class="fh">— 주판봇이 서두르고, 다 같이 확인하는 장면 (눌러서 펼치기)</span></summary>' + talk(pre, s["talk"]) + '</details>')
    out.append(f'<div class="workline">{e(s["work"])}</div>')
    if s.get("simple"):
        out.append(f'<p class="tip">{e(s["simple"])}</p>')
    q = s["quiz"]
    qo, qa = shuffled(q["q"], q["opts"], q["a"])
    opts = "".join(f'<button type="button" data-ok="{1 if i == qa else 0}">{e(o)}</button>' for i, o in enumerate(qo))
    out.append(f'<div class="quiz"><div class="q"><p>확인 퀴즈 · {e(q["q"])}</p><div class="opts">{opts}</div><div class="why">{e(q["ex"])}</div></div></div>')
    out.append('</div></article>')
    return "\n".join(out)


def part_page(mod):
    _QN[0] = 0
    P = mod.PART
    pre = "../"
    n = P["n"]
    page = f"parts/{P['file']}"
    url = SITE + page
    o = [head(pre, P["title"] + " | " + SERIES, P["desc"], url), nav(pre, n)]
    if n == 0:
        gl = [("α", 6, 12, 1.0), ("Σ", 22, 34, .8), ("Ω", 78, 10, 1.1), ("π", 90, 40, .7), ("λ", 62, 30, .7), ("Δ", 40, 8, .7), ("ψ", 12, 50, .6)]
    else:
        gl = [("α", 8, 14, 1.1), ("β", 26, 36, .85), ("Γ", 70, 12, 1.0), ("δ", 88, 36, .8), ("Δ", 48, 8, .7)]
    lineup = [("asst", "smile"), ("sia", "smile"), ("moa", "smile"), ("robo", "happy"), ("fly", "clip"), ("doc", "front")]
    o.append(f'<header class="hero" id="cover"><div class="wrap">{cover_img(pre, n) if n in COVERS else cover(pre, gl, lineup)}<div class="hero-grid"><div>'
             f'<div class="eyebrow">{e(P["eyebrow"])}</div><h1>{e(P["h1"])}<small>{e(P["small"])}</small></h1><p class="lead">{e(P["lead"])}</p>'
             f'<div class="btns"><a class="bt primary" href="#{P["steps"][0]["id"]}">▶ 단계 1부터</a><a class="bt" href="../index.html">목차로</a>'
             f'<a class="bt" href="#exam">✎ 쪽지시험</a></div></div>'
             f'<div class="log" aria-label="연구실 대화"><div class="lab">[LOG] 특강실 · 오후 2시</div>{"".join(say(pre, *x) for x in P["hero_talk"])}</div></div></div></header>')
    f3 = P["first3"]
    rv = P["review"]
    rows = "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>" for a, b in rv["rows"])
    ab = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in P["abbr"])
    o.append(f'''<section id="first"><div class="wrap"><h2>처음 오신 분께 — 이 페이지를 3줄로</h2>
<div class="first3"><div class="box"><h3>무엇을</h3><p>{e(f3[0])}</p></div><div class="box"><h3>왜 중요한가</h3><p>{e(f3[1])}</p></div><div class="box"><h3>업무에서는</h3><p>{e(f3[2])}</p></div></div>
<p>수식이나 코드를 몰라도 괜찮아요. 글자마다 <b>상황 → 말로 푼 원리 → 모양 → 뜻 → 작은 숫자 예시</b> 순서로 가요. 막히는 곳에서는 멈춰도 괜찮습니다. 처음엔 다들 기호 앞에서 오래 머물러요.</p>
<div class="box" style="margin:14px 0;background:#fff"><h3 style="margin:0 0 6px;font-size:17px">{e(rv["title"])}</h3><div class="tblwrap"><table class="mini">{rows}</table></div><p style="margin:8px 0 0;font-size:15px">{rv["note"]}</p></div>
<details><summary>이 페이지에 나오는 영어 이름 풀이</summary><div class="in"><dl class="abbr">{ab}</dl></div></details></div></section>''')
    cast = "".join(f'<div class="c"><img src="{spr(pre, w, m, True)}" alt="" width="72" height="72"><div><b>{e(nm)}</b><span>{e(d)}</span></div></div>' for w, m, nm, d in P.get("cast", DEFAULT_CAST))
    o.append(f'<section id="cast"><div class="wrap"><h2>등장인물</h2><p class="sub">강사 하나, 수강생 셋, 참관인 둘이에요.</p><div class="cast">{cast}</div></div></section>')
    # 큰 그림
    rt = []
    for p in L.PARTS:
        on = " on" if p["n"] == n else ""
        if p["n"] in PUBLISHED:
            link = f'<a href="part{p["n"]:02d}.html">{p["n"]}부 · {e(p["title"])}</a>'
        else:
            link = f'<span>{p["n"]}부 · {e(p["title"])}</span> <em>준비 중</em>'
        rt.append(f'<li class="rp{on}">{link}<small>{e(p["sub"])}</small></li>')
    prev_ = "처음 시작" if n == 0 else f"{n-1}부"
    next_ = L.PARTS[n + 1]["title"] if n + 1 < len(L.PARTS) else "끝"
    o.append(f'<section id="map"><div class="wrap"><h2>큰 그림 — 지금 어디쯤일까요</h2>'
             f'<p class="mapline">앞: <b>{e(prev_)}</b> → 지금: <b>{n}부 · {e(P["h1"].split("·",1)[-1].strip())}</b> → 다음: <b>{(str(n+1) + "부 · " + e(next_)) if n + 1 < len(L.PARTS) else "실전 연습장"}</b></p>'
             f'<ol class="route-list">{"".join(rt)}<li class="rp"><a href="../practice/index.html">마지막 장 · 실전 연습장</a><small>배운 기호로 숫자를 직접 움직여 보는 네 장면</small></li></ol></div></section>')
    o.append('<main id="parts"><div class="wrap">')
    total = len(P["steps"])
    for i, s in enumerate(P["steps"], 1):
        o.append(step_html(pre, s, i, total, P, mod.__dict__))
    # 막간 이야기
    it = P.get("interlude")
    if it:
        imgs = it.get("images", {})
        sc = "".join(f'<h4 class="h4">{e(h)}</h4>'
                     + (f'<figure class="scene"><img src="{pre}assets/img/{imgs[i][0]}" alt="{e(imgs[i][1])}" width="1200" height="800" loading="lazy"><figcaption>{e(imgs[i][2])}</figcaption></figure>' if i in imgs else "")
                     + talk(pre, lines) for i, (h, lines) in enumerate(it["scenes"]))
        rows = "".join(f'<tr><td class="gg big">{e(g)}</td><td>{e(nick)}</td><td><b>{e(ko)}</b></td><td><code>{e(en)}</code></td><td>{e(tip)}</td></tr>' for g, nick, ko, en, tip in it["table"])
        q = it["quiz"]
        qo, qa = shuffled(q["q"], q["opts"], q["a"])
        opts = "".join(f'<button type="button" data-ok="{1 if i == qa else 0}">{e(op)}</button>' for i, op in enumerate(qo))
        o.append(f'<article class="card level interlude" id="{it["id"]}"><div class="ch"><div><h3>{e(it["title"])}</h3><span class="cmd">{e(it["sub"])}</span></div><span class="cnum">막간</span></div><div class="cbody">'
                 f'{sc}<h4 class="h4">주판봇의 연결표 — 모아 별명 → 진짜 이름</h4><div class="tblwrap"><table class="mini nick"><tr><th>글자</th><th>모아 별명</th><th>진짜 이름</th><th>영어</th><th>구별 포인트</th></tr>{rows}</table></div>'
                 f'<h4 class="h4">그 뒤</h4>{talk(pre, it["after"])}'
                 f'<div class="quiz"><div class="q"><p>확인 퀴즈 · {e(q["q"])}</p><div class="opts">{opts}</div><div class="why">{e(q["ex"])}</div></div></div></div></article>')
    # AI 판단 코너
    a = P["ai"]
    chk = "".join(f"<li>{e(c)}</li>" for c in a["check"])
    o.append(f'<section class="ai-sec" id="ai"><div class="ai"><h3>🔍 {e(a["title"])}</h3><p class="aiq">{e(a["prompt"])}</p><p class="aia">{e(a["answer"])}</p>'
             f'{talk(pre, a["talk"])}<p><b>확인 질문 세 가지</b></p><ol>{chk}</ol></div></section>')
    # 시험
    x = P["exam"]
    qs = []
    for qi, q in enumerate(x["qs"]):
        qo, qa = shuffled(q["q"], q["o"], q["a"])
        opts = "".join(f'<label><input type="radio" name="q{qi}" value="{oi}">{e(op)}</label>' for oi, op in enumerate(qo))
        qs.append(f'<div class="q" data-a="{qa}"><p>{qi+1}. {e(q["q"])}</p><div class="opts">{opts}</div><div class="ex">{e(q["ex"])}</div></div>')
    o.append(f'''<section class="exam" id="exam" data-pass="{x["pass_n"]}"><div class="eh"><img src="{spr(pre, *x["examiner"], big=True)}" alt="주판봇" class="exam-who"><div><h3>{e(x["title"])}</h3><p>{e(x["intro"])}</p></div></div>
{"".join(qs)}<div class="btns"><button type="button" class="bt primary ex-grade">채점하기</button><button type="button" class="bt ex-reset">다시 풀기</button></div>
<div class="score" aria-live="polite"></div>
<div class="verdict v-pass" hidden>{say(pre, *x["pass_talk"])}</div><div class="verdict v-fail" hidden>{say(pre, *x["fail_talk"])}</div>
<p class="tip">점수는 이 화면에서만 보이고 저장되지 않아요. 몇 번이든 다시 풀 수 있어요.</p></section>''')
    o.append('</div></main>')
    if n + 1 < len(L.PARTS):
        nxt = L.PARTS[n + 1]
        nlink = f'<a href="part{nxt["n"]:02d}.html">{nxt["n"]}부 · {e(nxt["title"])}</a>' if nxt["n"] in PUBLISHED else f'{nxt["n"]}부 · {e(nxt["title"])} (준비 중)'
        nsub = nxt["sub"]
    else:
        nlink, nsub = '<a href="../practice/index.html">마지막 장 · 실전 연습장</a>', "배운 기호로 숫자를 직접 움직여 보는 네 장면"
    prv = f'<a href="part{n-1:02d}.html">← {n-1}부</a> · ' if n > 0 else ""
    o.append(f'<section id="outro"><div class="wrap"><h2>정리 — 오늘 배운 것</h2>{talk(pre, P["outro"])}'
             f'<div class="workline">{prv}다음: {nlink} — {e(nsub)}</div></div></section>')
    # θ̂ 같은 결합 모자 기호는 글꼴마다 어긋나므로 CSS로 그린다 (본문에만, head·JSON 제외)
    o = [o[0]] + [_hat(x) for x in o[1:]]
    k = P["kg"]
    o.append(kg_blocks(page, P["title"], f"{n:02d}", k["about"], k["nodes"], k["edges"]))
    o.append(footer())
    o.append(f"<script>\n{JS}\n</script>\n<script src=\"../kg/kgx.js\"></script>\n</body>\n</html>\n")
    return "".join(o)


def index_page():
    pre = ""
    title = SERIES + " — α부터 ω까지 읽어 보기"
    desc = "시아·모아·하루가 주판봇에게 그리스 문자 24자를 배우는 특강. 읽는 법, 대·소문자 모양, 공학·통계·경제에서의 뜻을 작은 숫자 예시로 익혀요."
    o = [head(pre, title, desc, SITE), nav(pre, "index")]
    gl = [("α", 6, 12, 1.1), ("β", 20, 40, .8), ("Σ", 36, 10, .9), ("λ", 60, 34, .8), ("Ω", 78, 8, 1.1), ("π", 92, 42, .7), ("Δ", 50, 50, .6)]
    lineup = [("asst", "smile"), ("sia", "smile"), ("moa", "cheer"), ("robo", "happy"), ("fly", "clip"), ("doc", "front")]
    hero = [
        ("robo", "happy", "삐빅! 주판봇의 그리스 문자 특강. α부터 ω까지 24자를 같이 읽어 보자!"),
        ("sia", "smile", "통계 결과표의 기호를 막힘없이 읽고 싶어요."),
        ("moa", "cheer", "저는 헷갈리는 모양을 전부 찾아낼 거예요!"),
        ("asst", "smile", "공학 책의 기호를 소리 내어 읽는 게 목표예요."),
        ("doc", "front", "결과를 확인하는 습관도 같이 챙겨 갈게요."),
    ]
    o.append(f'<header class="hero" id="cover"><div class="wrap">{cover_img(pre, "index")}<div class="hero-grid"><div>'
             f'<div class="eyebrow">AHNBOAT LAB · 기호 읽기 특강</div><h1>주판봇의 그리스 문자 특강<small>α부터 ω까지 읽어 보기 — 8부 · 24자 · 쪽지시험 8회</small></h1>'
             f'<p class="lead">공학·통계·경제 문서에 나오는 그리스 문자를 처음부터 차근차근 읽어 봐요. 글자마다 읽는 법, 대·소문자 모양, 분야별 뜻을 작은 숫자 예시와 함께 봅니다.</p>'
             f'<div class="btns"><a class="bt primary" href="parts/part00.html">▶ 0부부터 시작</a><a class="bt" href="parts/part01.html">1부 · α β γ δ</a><a class="bt" href="#all24">24자 표 보기</a></div>'
             f'<div class="kpis"><div class="kpi g"><b>8</b><span>부</span></div><div class="kpi m"><b>24</b><span>글자</span></div>'
             f'<div class="kpi a"><b>8</b><span>쪽지시험</span></div><div class="kpi r"><b>{len(PUBLISHED)}</b><span>공개된 부</span></div></div></div>'
             f'<div class="log" aria-label="연구실 대화"><div class="lab">[LOG] 특강실 · 첫날</div>{"".join(say(pre, *x) for x in hero)}</div></div></div></header>')
    o.append('''<section id="first"><div class="wrap"><h2>처음 오신 분께 — 이 특강을 3줄로</h2>
<div class="first3"><div class="box"><h3>무엇을</h3><p>그리스 문자 24자의 이름, 모양, 자주 쓰는 뜻을 네 글자씩 익혀요.</p></div>
<div class="box"><h3>왜 중요한가</h3><p>보고서·논문·AI 결과 화면의 기호를 읽지 못하면 그 줄을 건너뛰게 돼요. 읽을 수 있으면 물어볼 수도 있어요.</p></div>
<div class="box"><h3>업무에서는</h3><p>"α = 0.05", "ρ = 0.8", "σ = 4.2"를 보고 무엇을 뜻하는지, 무엇을 확인해야 하는지 바로 말할 수 있게 돼요.</p></div></div>
<p>외우는 특강이 아니에요. 각 부는 <b>상황 → 말로 푼 원리 → 모양 → 분야별 뜻 → 작은 숫자 예시 → 수식 한 줄 소리 내어 읽기 → 쪽지시험</b> 순서로 갑니다.</p></div></section>''')
    cast = [("robo", "smile", "주판봇", "강사. 빠르고 자신만만하지만 가끔 서둘러요."),
            ("asst", "smile", "조수 하루", "공학·물리 쪽 뜻을 묻는 수강생."),
            ("sia", "smile", "인턴 시아", "통계·경제 쪽 뜻을 묻는 수강생."),
            ("moa", "smile", "인턴 모아", "헷갈리는 모양을 짚는 수강생."),
            ("doc", "front", "박사", "참관인. 설명이 빠르면 멈추고 확인 질문을 던져요."),
            ("fly", "clip", "초파리 연구원", "의심 담당. \"그거 정말이야?\"")]
    cs = "".join(f'<div class="c"><img src="{spr(pre, w, m, True)}" alt="" width="72" height="72"><div><b>{e(nm)}</b><span>{e(d)}</span></div></div>' for w, m, nm, d in cast)
    o.append(f'<section id="cast"><div class="wrap"><h2>등장인물</h2><p class="sub">강사 하나, 수강생 셋, 참관인 둘이에요.</p><div class="cast">{cs}</div></div></section>')
    cards = []
    for p in L.PARTS:
        pub = p["n"] in PUBLISHED
        tag = '<span class="pk k0">공개</span>' if pub else '<span class="pk k2">준비 중</span>'
        inner = f'{tag}<b class="pn">{p["n"]}부</b><span class="pt-t">{e(p["title"])}</span><span class="pt-l">{e(p["letters"])}</span><small>{e(p["sub"])}</small>'
        cards.append(f'<a class="pcard" href="parts/part{p["n"]:02d}.html">{inner}</a>' if pub else f'<div class="pcard off">{inner}</div>')
    cards.append('<a class="pcard" href="practice/index.html"><span class="pk k0">공개</span><b class="pn">마지막 장</b><span class="pt-t">실전 연습장</span><span class="pt-l">네 장면 시뮬레이터</span><small>마케팅팀·품질관리실·실험실·통계실에서 숫자를 직접 움직이며 미션 풀기</small></a>')
    o.append(f'<section id="map"><div class="wrap"><h2>특강 목차 — 8부 + 실전 연습장</h2><p>앞 부에서 익힌 글자가 다음 부의 수식에 다시 나와요. 마지막 7부에서는 배운 글자로 수식 한 줄을 처음부터 끝까지 소리 내어 읽습니다.</p><div class="pgrid">{"".join(cards)}</div></div></section>')
    o.append(f'<section id="all24"><div class="wrap"><h2>24자 한눈에</h2><p>글자를 누르면 이름과 대표 뜻이 나와요. 회색 바탕은 대문자가 영문 대문자와 같은 모양인 글자예요.</p>{table24(pre)}</div></section>')
    o.append('<section id="outro"><div class="wrap"><h2>특강을 마치면</h2>' + talk(pre, [
        ("doc", "magic", "기호를 읽을 수 있으면 건너뛰지 않게 되고, 뜻은 분야부터 확인하게 돼요. 이 두 가지가 이 특강의 목표예요."),
        ("robo", "blush", "삐빅… 나는 서두르지 않기가 목표야. 0부에서 만나!")]) + '</div></section>')
    o.append(kg_blocks("index.html", title, "00", [], [
        ("lab:concept/greek-alphabet", "Concept", "그리스 문자", "Greek alphabet", "#all24", "α부터 ω까지 24자. 공학·통계·경제 수식에서 기호로 널리 쓴다."),
        ("lab:concept/mathematical-symbol", "Concept", "수식 기호", "Mathematical symbol", "#first", "자주 쓰는 개념에 붙이는 짧은 이름표. 뜻은 대부분 분야의 관례로 정해진다."),
    ], [("lab:concept/greek-alphabet", "lab:partOf", "lab:concept/mathematical-symbol")]))
    o.append(footer())
    o.append(f"<script>\n{JS}\n</script>\n<script src=\"kg/kgx.js\"></script>\n</body>\n</html>\n")
    return "".join(o)


def practice_page():
    pre = "../"
    title = "실전 연습장 | " + SERIES
    desc = "배운 그리스 문자로 숫자를 직접 움직여 보는 네 장면: 마케팅팀(α β ε), 품질관리실(κ), 실험실(λ ω), 통계실(μ σ). 미션 12개 자동 판정."
    body = open(os.path.join(B, "practice_body.html"), encoding="utf-8").read()
    pjs = open(os.path.join(B, "practice.js"), encoding="utf-8").read()
    o = [head(pre, title, desc, SITE + "practice/index.html"), nav(pre, "practice"), body]
    o.append(kg_blocks("practice/index.html", title, "99", [], [
        ("lab:method/summary-hides", "Method", "요약값이 빠뜨린 것 묻기", "Ask what a summary leaves out", "#practice", "β·κ·λ·σ 같은 요약값은 튀는 값, 우연, 조건, 퍼짐 중 무엇을 빼고 요약했는지 함께 본다."),
        ("lab:term/cohens-kappa", "Term", "코헨의 카파", "Cohen's kappa", "#qc", "우연을 뺀 일치도."),
        ("lab:term/wavelength", "Term", "파장", "Wavelength", "#lab", "빠르기 ÷ 진동수."),
        ("lab:term/standard-deviation", "Term", "표준편차", "Standard deviation", "#st", "평균에서 평균적으로 떨어진 정도."),
    ], [("lab:method/summary-hides", "lab:relatedTo", "lab:term/standard-deviation")]))
    o.append(footer())
    o.append(f"<script>\n{JS}\n</script>\n<script>\n{pjs}\n</script>\n<script src=\"../kg/kgx.js\"></script>\n</body>\n</html>\n")
    return "".join(o)


def main():
    for f in sorted(glob.glob(os.path.join(B, "parts", "p*.py"))):
        mod = load(f, os.path.basename(f)[:-3])
        out = os.path.join(ROOT, "parts", mod.PART["file"])
        open(out, "w", encoding="utf-8").write(part_page(mod))
        print("wrote", os.path.relpath(out, ROOT))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(index_page())
    os.makedirs(os.path.join(ROOT, "practice"), exist_ok=True)
    open(os.path.join(ROOT, "practice", "index.html"), "w", encoding="utf-8").write(practice_page())
    print("wrote practice/index.html")
    print("wrote index.html")


if __name__ == "__main__":
    main()
