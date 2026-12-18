"""그리스 문자 24자 기본 자료. 모든 페이지의 표·연습장이 여기서 나온다.

필드: no, up(대문자), lo(소문자), ko(한글 이름), en(영어 이름), say(영어권에서 읽는 소리, 한글 근사),
      latin(대문자가 영문 대문자와 같은 모양이면 그 글자), rep(대표 뜻 하나), part(다루는 부)
"""

LETTERS = [
    dict(no=1,  up="Α", lo="α", ko="알파",   en="alpha",   say="앨퍼",       latin="A", rep="유의수준 · 각도",            part=1),
    dict(no=2,  up="Β", lo="β", ko="베타",   en="beta",    say="베이터·비터", latin="B", rep="회귀계수 · 전류 이득",       part=1),
    dict(no=3,  up="Γ", lo="γ", ko="감마",   en="gamma",   say="개머",       latin="",  rep="전단 변형률 · 감마 함수",    part=1),
    dict(no=4,  up="Δ", lo="δ", ko="델타",   en="delta",   say="델터",       latin="",  rep="변화량",                    part=1),
    dict(no=5,  up="Ε", lo="ε", ko="엡실론", en="epsilon", say="엡실런",     latin="E", rep="오차항 · 유전율",            part=2),
    dict(no=6,  up="Ζ", lo="ζ", ko="제타",   en="zeta",    say="제이터·지터", latin="Z", rep="감쇠비 · 제타 함수",         part=2),
    dict(no=7,  up="Η", lo="η", ko="에타",   en="eta",     say="에이터·이터", latin="H", rep="효율",                      part=2),
    dict(no=8,  up="Θ", lo="θ", ko="세타",   en="theta",   say="세이터·시터", latin="",  rep="각도 · 추정할 모수",         part=2),
    dict(no=9,  up="Ι", lo="ι", ko="요타",   en="iota",    say="아이오터",   latin="I", rep="기호로는 드묾 ('아주 조금')", part=3),
    dict(no=10, up="Κ", lo="κ", ko="카파",   en="kappa",   say="캐퍼",       latin="K", rep="열전도율 · 일치도 계수",     part=3),
    dict(no=11, up="Λ", lo="λ", ko="람다",   en="lambda",  say="램더",       latin="",  rep="파장 · 고윳값 · 평균 발생 수", part=3),
    dict(no=12, up="Μ", lo="μ", ko="뮤",     en="mu",      say="뮤",         latin="M", rep="평균 · 마이크로(백만분의 1)", part=3),
    dict(no=13, up="Ν", lo="ν", ko="뉴",     en="nu",      say="뉴",         latin="N", rep="진동수 · 자유도",            part=4),
    dict(no=14, up="Ξ", lo="ξ", ko="크사이", en="xi",      say="자이·크사이", latin="",  rep="확률변수 · 좌표",            part=4),
    dict(no=15, up="Ο", lo="ο", ko="오미크론", en="omicron", say="오미크런",  latin="O", rep="기호로는 거의 안 씀",        part=4),
    dict(no=16, up="Π", lo="π", ko="파이",   en="pi",      say="파이",       latin="",  rep="원주율 · 곱 기호(Π)",        part=4),
    dict(no=17, up="Ρ", lo="ρ", ko="로",     en="rho",     say="로우",       latin="P", rep="밀도 · 상관계수",            part=5),
    dict(no=18, up="Σ", lo="σ", ko="시그마", en="sigma",   say="시그머",     latin="",  rep="합계(Σ) · 표준편차(σ)",      part=5),
    dict(no=19, up="Τ", lo="τ", ko="타우",   en="tau",     say="타우",       latin="T", rep="시간 상수 · 토크",           part=5),
    dict(no=20, up="Υ", lo="υ", ko="입실론", en="upsilon", say="업실런",     latin="Y", rep="기호로는 드묾",              part=5),
    dict(no=21, up="Φ", lo="φ", ko="파이(피)", en="phi",   say="파이·피",    latin="",  rep="위상각 · 정규분포 누적 확률(Φ)", part=6),
    dict(no=22, up="Χ", lo="χ", ko="카이",   en="chi",     say="카이",       latin="X", rep="카이제곱 분포",              part=6),
    dict(no=23, up="Ψ", lo="ψ", ko="프사이", en="psi",     say="사이·프사이", latin="",  rep="파동함수",                  part=6),
    dict(no=24, up="Ω", lo="ω", ko="오메가", en="omega",   say="오메가",     latin="",  rep="각속도(ω) · 옴·표본공간(Ω)", part=6),
]

PARTS = [
    dict(n=0, title="오리엔테이션", letters="24자 한눈에",   sub="왜 문자 하나로 쓰는지, 24자 전체 표"),
    dict(n=1, title="α β γ δ",     letters="알파·베타·감마·델타",  sub="대문자와 소문자가 둘 다 쓰이는 경우"),
    dict(n=2, title="ε ζ η θ",     letters="엡실론·제타·에타·세타", sub="오차항, 효율, 모수"),
    dict(n=3, title="ι κ λ μ",     letters="요타·카파·람다·뮤",     sub="λ 하나가 여러 뜻으로 갈리는 예"),
    dict(n=4, title="ν ξ ο π",     letters="뉴·크사이·오미크론·파이", sub="영문자와 닮아서 헷갈리는 문자"),
    dict(n=5, title="ρ σ τ υ",     letters="로·시그마·타우·입실론",  sub="σ와 Σ, 표준편차와 합계 기호"),
    dict(n=6, title="φ χ ψ ω",     letters="파이·카이·프사이·오메가", sub="χ² 분포, ω와 Ω"),
    dict(n=7, title="수료 특강",    letters="수식 한 줄 읽기",      sub="σ² = Σ(x − μ)² / N 을 소리 내어 읽기 + 수료 시험"),
]

assert len(LETTERS) == 24
assert sum(1 for L in LETTERS if L["latin"]) == 14
