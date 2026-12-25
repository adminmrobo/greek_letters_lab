**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 주판봇의 그리스 문자 특강 — α부터 ω까지 읽어 보기

시아·모아·하루가 주판봇에게 그리스 문자 24자를 배우는 연구실 해설 시리즈입니다.
글자마다 **읽는 법 → 대·소문자 모양 → 분야별 뜻(공학·통계·경제) → 작은 숫자 예시 → 수식 한 줄 소리 내어 읽기** 순서로 가고, 부마다 주판봇의 쪽지시험이 있어요.

- 사이트: https://adminmrobo.github.io/greek_letters_lab/
- 대상: 공학·통계·경제 문서의 기호를 처음 읽어 보는 분

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/greek_letters_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/greek_letters_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/greek_letters_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/greek_letters_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/greek_letters_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/greek_letters_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/greek_letters_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 목차

| 부 | 글자 | 중심 내용 | 상태 |
|---|---|---|---|
| [0부](parts/part00.html) | 오리엔테이션 | 왜 문자 하나로 쓰나, 24자 전체 표, 영문자와 같은 모양의 대문자 14자 | 공개 |
| [1부](parts/part01.html) | α β γ δ | 유의수준 α, 기울기 β, 전단 변형률 γ, 변화량 Δ | 공개 |
| [2부](parts/part02.html) | ε ζ η θ | 오차항 ε, 감쇠비·제타 함수 ζ, 효율 η, 참값 θ와 추정값 θ̂ | 공개 |
| [3부](parts/part03.html) | ι κ λ μ | 번호 목록 ι, 카파 일치도 κ, 단위로 가르는 λ, 평균·마이크로 μ | 공개 |
| [4부](parts/part04.html) | ν ξ ο π | 자유도 ν, 확률변수·기댓값 ξ, 쓰지 않는 ο와 빅 오, 원주율·물가·곱 기호 π | 공개 |
| [5부](parts/part05.html) | ρ σ τ υ | 밀도·상관계수 ρ, 표준편차 σ와 합 기호 Σ, 토크·세율 τ, 닮은꼴 비교 | 공개 |
| [6부](parts/part06.html) | φ χ ψ ω | 황금비·도면 지름 φ, 카이제곱 χ², 파동함수 ψ와 단위 psi, 옴 Ω·각속도 ω | 공개 |
| [7부](parts/part07.html) | 수료 특강 | σ² = Σ(x − μ)² / N, AI 결과 화면, ω = 2πf, 생산함수 읽기 + 수료 시험 10문제 | 공개 |

| [실전 연습장](practice/index.html) | 마지막 장 | 마케팅팀(α β ε)·품질관리실(κ)·실험실(λ ω)·통계실(μ σ) 네 장면, 미션 12개 자동 판정 | 공개 |

## 등장인물

| 인물 | 역할 |
|---|---|
| 주판봇 | 강사. 빠르고 자신만만하지만 가끔 서둘러요 |
| 조수 하루 | 공학·물리 쪽 뜻을 묻는 수강생. 수식 상자의 질문 담당 |
| 인턴 시아 | 통계·경제 쪽 뜻을 묻는 수강생 |
| 인턴 모아 | 헷갈리는 모양을 짚는 수강생 |
| 박사 | 참관인. 확인 질문을 던져요 |
| 초파리 연구원 | 의심 담당 |

## 폴더 구성

```
greek_letters_lab/
├── index.html          # 특강 목차 + 24자 전체 표
├── parts/              # part00.html ~ part07.html (빌드 결과)
├── practice/           # 마지막 장 · 실전 연습장 (빌드 결과)
├── assets/chars/       # 캐릭터 그림 (연구실 캐릭터 팩)
├── assets/img/         # 표지·공유 미리보기 그림
├── kg/kgx.js           # 지식 색인·온톨로지 꾸러미 모듈
└── build/
    ├── build.py        # 페이지 조립기: python3 build/build.py
    ├── letters.py      # 24자 기본 자료(이름·영어 이름·소리·대표 뜻·다루는 부)
    ├── parts/pNN.py    # 부마다 문구·대화·퀴즈·시험 자료
    ├── practice_body.html · practice.js   # 실전 연습장
    ├── base.css · extra.css · page.js
```

문구는 `build/parts/pNN.py`에만 적고, `python3 build/build.py`로 `index.html`과 `parts/*.html`을 다시 만듭니다.

## 출처와 표기

- 출발점: @eeanimation의 인포그래픽 「Greek Letters in STEM — Common symbols and their meanings」. 설명·예시·연습 문제는 새로 만들었습니다.
- 그리스 문자의 뜻은 분야의 관례이며 문서마다 다를 수 있어요.
- 광고비·매출·부품 숫자는 연습용 예시값입니다.

글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표
캐릭터 이름·설정·그림 © 안상선

---

<a id="en"></a>

# AbaBot's Greek Letter Special Lecture — read from α to ω

A lab-commentary series where Sia, Moa, and Haru learn the 24 Greek letters from AbaBot.
Each letter goes **how to read it → uppercase and lowercase forms → meaning by field (engineering, statistics, economics) → a small numeric example → read one formula line aloud**, and each part ends with an AbaBot quiz.

- Site: https://adminmrobo.github.io/greek_letters_lab/index.en.html
- For: people reading symbols in engineering, statistics, and economics documents for the first time

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` (or similar) to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/greek_letters_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/greek_letters_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/greek_letters_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/greek_letters_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/greek_letters_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/greek_letters_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/greek_letters_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Part | Letters | Main content | Status |
|---|---|---|---|
| [Part 0](parts/part00.en.html) | Orientation | Why use a single letter, the full 24-letter table, the 14 uppercase letters that look like English letters | Public |
| [Part 1](parts/part01.en.html) | α β γ δ | Significance level α, slope β, shear strain γ, change Δ | Public |
| [Part 2](parts/part02.en.html) | ε ζ η θ | Error term ε, damping ratio and zeta function ζ, efficiency η, true value θ and estimate θ̂ | Public |
| [Part 3](parts/part03.en.html) | ι κ λ μ | Index ι, kappa agreement κ, wavelength by unit λ, mean and micro μ | Public |
| [Part 4](parts/part04.en.html) | ν ξ ο π | Degrees of freedom ν, random variable and expectation ξ, unused ο and big O, pi π for circle ratio, prices, and product | Public |
| [Part 5](parts/part05.en.html) | ρ σ τ υ | Density and correlation ρ, standard deviation σ and summation Σ, torque and tax rate τ, comparison of similar figures | Public |
| [Part 6](parts/part06.en.html) | φ χ ψ ω | Golden ratio and drawing diameter φ, chi-square χ², wave function ψ and the unit psi, ohm Ω and angular velocity ω | Public |
| [Part 7](parts/part07.en.html) | Completion lecture | σ² = Σ(x − μ)² / N, AI result screen, ω = 2πf, reading the production function + 10-question completion exam | Public |

| [Practice Workbook](practice/index.en.html) | Final chapter | Four scenes: marketing team (α β ε), quality control office (κ), lab (λ ω), statistics room (μ σ), 12 missions auto-graded | Public |

## Characters

| Character | Role |
|---|---|
| AbaBot | Instructor. Fast and confident, but sometimes rushes |
| Assistant Haru | A student who asks about the engineering and physics meanings. Handles the questions in the formula boxes |
| Intern Sia | A student who asks about the statistics and economics meanings |
| Intern Moa | A student who points out easily confused shapes |
| Doctor | Observer. Asks checking questions |
| Fruit Fly Researcher | In charge of skepticism |

## Folder structure

```
greek_letters_lab/
├── index.html          # 특강 목차 + 24자 전체 표
├── parts/              # part00.html ~ part07.html (빌드 결과)
├── practice/           # 마지막 장 · 실전 연습장 (빌드 결과)
├── assets/chars/       # 캐릭터 그림 (연구실 캐릭터 팩)
├── assets/img/         # 표지·공유 미리보기 그림
├── kg/kgx.js           # 지식 색인·온톨로지 꾸러미 모듈
└── build/
    ├── build.py        # 페이지 조립기: python3 build/build.py
    ├── letters.py      # 24자 기본 자료(이름·영어 이름·소리·대표 뜻·다루는 부)
    ├── parts/pNN.py    # 부마다 문구·대화·퀴즈·시험 자료
    ├── practice_body.html · practice.js   # 실전 연습장
    ├── base.css · extra.css · page.js
```

Write the text only in `build/parts/pNN.py`, then regenerate `index.html` and `parts/*.html` with `python3 build/build.py`.

## Sources and credits

- Starting point: the infographic "Greek Letters in STEM — Common symbols and their meanings" by @eeanimation. The explanations, examples, and practice problems were newly written.
- The meanings of Greek letters are conventions of each field and may differ from document to document.
- Ad spend, sales, and part figures are example values for practice.

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and illustrations © Ahn Sangsun

---

<a id="zh"></a>

# 主判宝的希腊字母特别讲座——从 α 读到 ω

西娅、茉雅和 Haru 跟随主判宝学习 24 个希腊字母的实验室讲解系列。
每个字母按**读法 → 大小写形状 → 各领域含义（工程、统计、经济）→ 小数字示例 → 朗读一行公式**的顺序进行，每部分结束后都有主判宝的小测验。

- 网站：https://adminmrobo.github.io/greek_letters_lab/index.zh.html
- 对象：第一次阅读工程、统计、经济文档中符号的读者

## 语言

本系列有韩语原版和 6 个外语版本可供阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。通过译文地址进入则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/greek_letters_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/greek_letters_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/greek_letters_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/greek_letters_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/greek_letters_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/greek_letters_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/greek_letters_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 部分 | 字母 | 核心内容 | 状态 |
|---|---|---|---|
| [第0部分](parts/part00.zh.html) | 导览 | 为什么用字母表示、24 个字母的完整表格、与英文字母形状相同的 14 个大写字母 | 公开 |
| [第1部分](parts/part01.zh.html) | α β γ δ | 显著性水平 α、斜率 β、剪切应变 γ、变化量 Δ | 公开 |
| [第2部分](parts/part02.zh.html) | ε ζ η θ | 误差项 ε、阻尼比·zeta 函数 ζ、效率 η、真值 θ 与估计值 θ̂ | 公开 |
| [第3部分](parts/part03.zh.html) | ι κ λ μ | 编号列表 ι、kappa 一致性系数 κ、以单位划分的 λ、均值·微 μ | 公开 |
| [第4部分](parts/part04.zh.html) | ν ξ ο π | 自由度 ν、随机变量·期望 ξ、不使用的 ο 与大 O、圆周率·物价·乘号 π | 公开 |
| [第5部分](parts/part05.zh.html) | ρ σ τ υ | 密度·相关系数 ρ、标准差 σ 与求和符号 Σ、扭矩·税率 τ、相似比较 | 公开 |
| [第6部分](parts/part06.zh.html) | φ χ ψ ω | 黄金比·图纸直径 φ、卡方 χ²、波函数 ψ 与单位 psi、欧姆 Ω·角速度 ω | 公开 |
| [第7部分](parts/part07.zh.html) | 结业讲座 | σ² = Σ(x − μ)² / N，AI 结果界面，ω = 2πf，生产函数阅读 + 10 题结业测试 | 公开 |

| [实战练习场](practice/index.zh.html) | 最后一章 | 营销部（α β ε）·质量管理室（κ）·实验室（λ ω）·统计室（μ σ）四个场景，12 个任务自动判定 | 公开 |

## 登场人物

| 人物 | 角色 |
|---|---|
| 主判宝 | 讲师。快速而自信，偶尔也会急于求成 |
| 助手 Haru | 询问工程·物理含义的学员，负责公式框中的提问 |
| 实习生西娅 | 询问统计·经济含义的学员 |
| 实习生茉雅 | 指出容易混淆形状的学员 |
| 博士 | 旁听者。会提出确认性问题 |
| 果蝇研究员 | 负责质疑 |

## 文件夹结构

```
greek_letters_lab/
├── index.html          # 특강 목차 + 24자 전체 표
├── parts/              # part00.html ~ part07.html (빌드 결과)
├── practice/           # 마지막 장 · 실전 연습장 (빌드 결과)
├── assets/chars/       # 캐릭터 그림 (연구실 캐릭터 팩)
├── assets/img/         # 표지·공유 미리보기 그림
├── kg/kgx.js           # 지식 색인·온톨로지 꾸러미 모듈
└── build/
    ├── build.py        # 페이지 조립기: python3 build/build.py
    ├── letters.py      # 24자 기본 자료(이름·영어 이름·소리·대표 뜻·다루는 부)
    ├── parts/pNN.py    # 부마다 문구·대화·퀴즈·시험 자료
    ├── practice_body.html · practice.js   # 실전 연습장
    ├── base.css · extra.css · page.js
```

文案写在 `build/parts/pNN.py` 中，然后运行 `python3 build/build.py`，重新生成 `index.html` 和 `parts/*.html`。

## 来源与署名

- 出发点：@eeanimation 的信息图「Greek Letters in STEM — Common symbols and their meanings」。说明、示例和练习题为重新制作。
- 希腊字母的含义是各领域的惯例，不同文档中可能有所不同。
- 广告费、销售额、零件数字均为练习用示例值。

文：安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO
角色名、设定、插图 © 安尚善

---

<a id="ja"></a>

# アバボットによるギリシャ文字特別講座 — αからωまで読んでみよう

シア・モア・ハルがアバボットからギリシャ文字24字を学ぶ研究室解説シリーズです。
文字ごとに**読み方 → 大文字・小文字の形 → 分野別の意味（工学・統計・経済） → 小さな数字の例 → 数式を一行声に出して読む**の順で進み、各部にはアバボットの小テストがあります。

- サイト: https://adminmrobo.github.io/greek_letters_lab/index.ja.html
- 対象: 工学・統計・経済の文書の記号を初めて読む方

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/greek_letters_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/greek_letters_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/greek_letters_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/greek_letters_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/greek_letters_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/greek_letters_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/greek_letters_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 部 | 文字 | 中心の内容 | 状態 |
|---|---|---|---|
| [0部](parts/part00.ja.html) | オリエンテーション | なぜ文字一つで書くのか、24字全体の表、英字と同じ形の大文字14字 | 公開 |
| [1部](parts/part01.ja.html) | α β γ δ | 有意水準α、傾きβ、せん断ひずみγ、変化量Δ | 公開 |
| [2部](parts/part02.ja.html) | ε ζ η θ | 誤差項ε、減衰比・ゼータ関数ζ、効率η、真値θと推定値θ̂ | 公開 |
| [3部](parts/part03.ja.html) | ι κ λ μ | 番号リストι、カッパ一致度κ、単位で分けるλ、平均・マイクロμ | 公開 |
| [4部](parts/part04.ja.html) | ν ξ ο π | 自由度ν、確率変数・期待値ξ、使わないοとビッグオー、円周率・物価・積記号π | 公開 |
| [5部](parts/part05.ja.html) | ρ σ τ υ | 密度・相関係数ρ、標準偏差σと和記号Σ、トルク・税率τ、相似の比較 | 公開 |
| [6部](parts/part06.ja.html) | φ χ ψ ω | 黄金比・図面の直径φ、カイ二乗χ²、波動関数ψと単位psi、オーム Ω・角速度ω | 公開 |
| [7部](parts/part07.ja.html) | 修了特別講座 | σ² = Σ(x − μ)² / N、AIの結果画面、ω = 2πf、生産関数の読み方 + 修了試験10問 | 公開 |

| [実践演習場](practice/index.ja.html) | 最後の章 | マーケティング課(α β ε)・品質管理室(κ)・実験室(λ ω)・統計室(μ σ)の四つの場面、ミッション12個を自動判定 | 公開 |

## 登場人物

| 人物 | 役割 |
|---|---|
| アバボット | 講師。速くて自信満々ですが、時々急ぎすぎます |
| 助手のハル | 工学・物理の意味を尋ねる受講者。数式ボックスの質問担当 |
| インターンのシア | 統計・経済の意味を尋ねる受講者 |
| インターンのモア | 紛らわしい形を指摘する受講者 |
| 博士 | 参観人。確認の質問を投げかけます |
| ショウジョウバエ研究員 | 疑いの担当 |

## フォルダ構成

```
greek_letters_lab/
├── index.html          # 특강 목차 + 24자 전체 표
├── parts/              # part00.html ~ part07.html (빌드 결과)
├── practice/           # 마지막 장 · 실전 연습장 (빌드 결과)
├── assets/chars/       # 캐릭터 그림 (연구실 캐릭터 팩)
├── assets/img/         # 표지·공유 미리보기 그림
├── kg/kgx.js           # 지식 색인·온톨로지 꾸러미 모듈
└── build/
    ├── build.py        # 페이지 조립기: python3 build/build.py
    ├── letters.py      # 24자 기본 자료(이름·영어 이름·소리·대표 뜻·다루는 부)
    ├── parts/pNN.py    # 부마다 문구·대화·퀴즈·시험 자료
    ├── practice_body.html · practice.js   # 실전 연습장
    ├── base.css · extra.css · page.js
```

文言は `build/parts/pNN.py` にだけ書き、`python3 build/build.py` で `index.html` と `parts/*.html` を作り直します。

## 出典と表記

- 出発点: @eeanimationのインフォグラフィック「Greek Letters in STEM — Common symbols and their meanings」。説明・例・練習問題は新たに作りました。
- ギリシャ文字の意味は分野の慣例であり、文書によって異なることがあります。
- 広告費・売上・部品の数字は練習用の例示値です。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表
キャラクター名・設定・絵 © 安相善

---

<a id="uz"></a>

# AbaBot yunon harflari maxsus darsi — α dan ω gacha o'qib chiqish

Shuningdek Sia, Moa va Haru AbaBot bilan yunon harflarining 24 ta belgisini o'rganadigan laboratoriya sharhlari seriyasi.
Har bir harf uchun **o'qilishi → bosh va kichik shakli → sohalar bo'yicha ma'nosi (muhandislik, statistika, iqtisod) → kichik raqamli misol → formulani bir qatorda ovoz chiqarib o'qish** tartibida boriladi; har bo'limda AbaBotning qisqa testi bor.

- Sayt: https://adminmrobo.github.io/greek_letters_lab/index.uz.html
- Auditoriya: muhandislik, statistika va iqtisod hujjatlaridagi belgilarni ilk marta o'qiyotganlar

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi versiyada ko'rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki o'ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o'tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi versiyaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Til fayllari `nom.til-kodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/greek_letters_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/greek_letters_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/greek_letters_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/greek_letters_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/greek_letters_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/greek_letters_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/greek_letters_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bo'lim | Harflar | Asosiy mazmun | Holat |
|---|---|---|---|
| [0-bo'lim](parts/part00.uz.html) | Yo'naltirish | Nega harf bilan yoziladi, 24 harfning to'liq jadvali, lotin harflariga o'xshash 14 ta bosh harf | Ochiq |
| [1-bo'lim](parts/part01.uz.html) | α β γ δ | Ahamiyat darajasi α, qiyalik β, siljish deformatsiyasi γ, o'zgarish Δ | Ochiq |
| [2-bo'lim](parts/part02.uz.html) | ε ζ η θ | Xato hadi ε, so'nish nisbati va zeta funksiyasi ζ, samaradorlik η, haqiqiy qiymat θ va taxmin θ̂ | Ochiq |
| [3-bo'lim](parts/part03.uz.html) | ι κ λ μ | Tartib raqamlari ι, kappa moslik κ, birlik bo'yicha ajratuvchi λ, o'rtacha va mikro μ | Ochiq |
| [4-bo'lim](parts/part04.uz.html) | ν ξ ο π | Erkinlik darajasi ν, tasodifiy miqdor va kutilma ξ, ishlatilmaydigan ο va katta O, aylana soni va narx indeksi va ko'paytirish belgisi π | Ochiq |
| [5-bo'lim](parts/part05.uz.html) | ρ σ τ υ | Zichlik va korrelyatsiya ρ, standart og'ish σ va yig'indi belgisi Σ, moment τ va soliq stavkasi, o'xshashlik taqqoslash | Ochiq |
| [6-bo'lim](parts/part06.uz.html) | φ χ ψ ω | Oltin nisbat va chizma diametri φ, xi-kvadrat χ², to'lqin funksiyasi ψ va psi birligi, om Ω va burchak tezligi ω | Ochiq |
| [7-bo'lim](parts/part07.uz.html) | Yakuniy maxsus dars | σ² = Σ(x − μ)² / N, AI natija ekrani, ω = 2πf, ishlab chiqarish funksiyasini o'qish + yakuniy imtihon 10 savol | Ochiq |

| [Amaliy mashq maydoni](practice/index.uz.html) | So'nggi bob | Marketing jamoasi (α β ε) · sifat nazorati (κ) · laboratoriya (λ ω) · statistika xonasi (μ σ) — to'rt sahna, 12 ta missiya avtomatik baholanadi | Ochiq |

## Qahramonlar

| Qahramon | Vazifasi |
|---|---|
| AbaBot | Ustoz. Tez va o'ziga ishonchli, lekin ba'zan shoshib qoladi |
| Yordamchi Haru | Muhandislik va fizika ma'nosini so'raydigan kursant. Formula qutisidagi savollar uchun mas'ul |
| Stajyor Sia | Statistika va iqtisod ma'nosini so'raydigan kursant |
| Stajyor Moa | Chalkash shakllarni ko'rsatadigan kursant |
| Doktor | Kuzatuvchi. Tasdiqlovchi savollar beradi |
| Meva pashshasi tadqiqotchisi | Shubha bo'yicha mas'ul |

## Papka tuzilishi

```
greek_letters_lab/
├── index.html          # 특강 목차 + 24자 전체 표
├── parts/              # part00.html ~ part07.html (빌드 결과)
├── practice/           # 마지막 장 · 실전 연습장 (빌드 결과)
├── assets/chars/       # 캐릭터 그림 (연구실 캐릭터 팩)
├── assets/img/         # 표지·공유 미리보기 그림
├── kg/kgx.js           # 지식 색인·온톨로지 꾸러미 모듈
└── build/
    ├── build.py        # 페이지 조립기: python3 build/build.py
    ├── letters.py      # 24자 기본 자료(이름·영어 이름·소리·대표 뜻·다루는 부)
    ├── parts/pNN.py    # 부마다 문구·대화·퀴즈·시험 자료
    ├── practice_body.html · practice.js   # 실전 연습장
    ├── base.css · extra.css · page.js
```

Matnlar faqat `build/parts/pNN.py` ichida yoziladi, `python3 build/build.py` bilan `index.html` va `parts/*.html` qayta yaratiladi.

## Manba va belgilash

- Boshlang'ich nuqta: @eeanimation infografikasi «Greek Letters in STEM — Common symbols and their meanings». Tushuntirishlar, misollar va mashqlar yangidan yaratilgan.
- Yunon harflarining ma'nosi soha an'anasiga bog'liq va hujjatdan hujjatga farq qilishi mumkin.
- Reklama xarajati, savdo va detal raqamlari mashq uchun namunaviy qiymatlar.

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Qahramon nomlari, sozlamalari va rasmlari © Ahn Sangsun

---

<a id="ru"></a>

# Специальная лекция АбаБота о греческих буквах — читаем от α до ω

Это серия лекций-разборов лаборатории, в которой Сия, Моа и Хару учатся греческим буквам (24 буквы) у АбаБота.
По каждой букве: **как читается → форма прописной и строчной → значение в областях (инженерия, статистика, экономика) → пример с маленькими числами → чтение формулы вслух**. В каждой части есть короткая проверка от АбаБота.

- Сайт: https://adminmrobo.github.io/greek_letters_lab/index.ru.html
- Для кого: тех, кто впервые читает символы в инженерных, статистических и экономических текстах

## Язык

Серия доступна на корейском оригинале и в шести зарубежных версиях.

- Как выбрать: в верхнем меню выберите поле 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы попадёте на версию на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/greek_letters_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/greek_letters_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/greek_letters_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/greek_letters_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/greek_letters_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/greek_letters_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/greek_letters_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Часть | Буквы | Основное содержание | Статус |
|---|---|---|---|
| [Часть 0](parts/part00.ru.html) | Ориентация | Зачем одна буква вместо слова, таблица всех 24 букв, 14 прописных букв, совпадающих с латинскими | Открыто |
| [Часть 1](parts/part01.ru.html) | α β γ δ | Уровень значимости α, наклон β, деформация сдвига γ, изменение Δ | Открыто |
| [Часть 2](parts/part02.ru.html) | ε ζ η θ | Ошибка ε, коэффициент демпфирования и дзета-функция ζ, КПД η, истинное значение θ и оценка θ̂ | Открыто |
| [Часть 3](parts/part03.ru.html) | ι κ λ μ | Порядковый номер ι, каппа κ согласия, длина волны λ по единицам, среднее μ и микро | Открыто |
| [Часть 4](parts/part04.ru.html) | ν ξ ο π | Степени свободы ν, случайная величина и математическое ожидание ξ, неиспользуемая ο и большое O, число π, инфляция и знак произведения | Открыто |
| [Часть 5](parts/part05.ru.html) | ρ σ τ υ | Плотность и коэффициент корреляции ρ, стандартное отклонение σ и знак суммы Σ, крутящий момент и налоговая ставка τ, сравнение подобий | Открыто |
| [Часть 6](parts/part06.ru.html) | φ χ ψ ω | Золотое сечение и диаметр φ, хи-квадрат χ², волновая функция ψ и единица psi, Ом Ω и угловая скорость ω | Открыто |
| [Часть 7](parts/part07.ru.html) | Специальная лекция для выпускников | σ² = Σ(x − μ)² / N, экран результатов ИИ, ω = 2πf, чтение производственной функции + итоговый тест из 10 вопросов | Открыто |

| [Практический задачник](practice/index.ru.html) | Последняя глава | Четыре сцены: отдел маркетинга (α β ε), отдел контроля качества (κ), лаборатория (λ ω), статистическая лаборатория (μ σ), 12 заданий с автоматической проверкой | Открыто |

## Действующие лица

| Персонаж | Роль |
|---|---|
| АбаБот | Преподаватель. Быстрый и уверенный, но иногда торопится |
| Ассистент Хару | Слушательница, задающая вопросы о значении в физике и инженерии. Ведёт вопросы в блоках с формулами |
| Стажёрка Сия | Слушательница, спрашивающая о значении в статистике и экономике |
| Стажёрка Моа | Слушательница, которая указывает на похожие формы |
| Доктор | Наблюдатель. Задаёт проверочные вопросы |
| Исследователь-дрозофила | Отвечает за скептицизм |

## Структура папок

```
greek_letters_lab/
├── index.html          # 특강 목차 + 24자 전체 표
├── parts/              # part00.html ~ part07.html (빌드 결과)
├── practice/           # 마지막 장 · 실전 연습장 (빌드 결과)
├── assets/chars/       # 캐릭터 그림 (연구실 캐릭터 팩)
├── assets/img/         # 표지·공유 미리보기 그림
├── kg/kgx.js           # 지식 색인·온톨로지 꾸러미 모듈
└── build/
    ├── build.py        # 페이지 조립기: python3 build/build.py
    ├── letters.py      # 24자 기본 자료(이름·영어 이름·소리·대표 뜻·다루는 부)
    ├── parts/pNN.py    # 부마다 문구·대화·퀴즈·시험 자료
    ├── practice_body.html · practice.js   # 실전 연습장
    ├── base.css · extra.css · page.js
```

Текст записывается только в `build/parts/pNN.py`; `python3 build/build.py` пересобирает `index.html` и `parts/*.html`.

## Источник и обозначения

- Исходная точка: инфографика @eeanimation «Greek Letters in STEM — Common symbols and their meanings». Объяснения, примеры и задачи созданы заново.
- Значения греческих букв — это соглашения дисциплины и могут различаться от документа к документу.
- Цифры по рекламе, выручке и деталям — учебные примерные значения.

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена, настройки и изображения персонажей © Ан Сансун

---

<a id="vi"></a>

# Lớp đặc biệt về chữ cái Hy Lạp của AbaBot — đọc từ α đến ω

Đây là loạt giải thích trong phòng thí nghiệm, nơi Sia, Moa và Haru học 24 ký tự Hy Lạp từ AbaBot.
Mỗi ký tự được trình bày theo thứ tự **cách đọc → hình dạng chữ hoa·chữ thường → nghĩa theo lĩnh vực (kỹ thuật·thống kê·kinh tế) → ví dụ số nhỏ → đọc to một dòng công thức**, và mỗi phần có bài kiểm tra nhỏ của AbaBot.

- Trang web: https://adminmrobo.github.io/greek_letters_lab/index.vi.html
- Đối tượng: những người lần đầu đọc ký hiệu trong tài liệu kỹ thuật·thống kê·kinh tế

## Ngôn ngữ

Loạt này có thể xem bằng bản gốc tiếng Hàn và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/greek_letters_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/greek_letters_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/greek_letters_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/greek_letters_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/greek_letters_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/greek_letters_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/greek_letters_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Phần | Chữ | Nội dung chính | Trạng thái |
|---|---|---|---|
| [Phần 0](parts/part00.vi.html) | Định hướng | Vì sao dùng một ký tự, bảng 24 ký tự, 14 chữ hoa có hình dạng giống chữ Latinh | Công khai |
| [Phần 1](parts/part01.vi.html) | α β γ δ | Mức ý nghĩa α, hệ số góc β, biến dạng cắt γ, biến thiên Δ | Công khai |
| [Phần 2](parts/part02.vi.html) | ε ζ η θ | Sai số ε, tỉ số tắt dần và hàm zeta ζ, hiệu suất η, giá trị thật θ và ước lượng θ̂ | Công khai |
| [Phần 3](parts/part03.vi.html) | ι κ λ μ | Chỉ số đếm ι, hệ số nhất trí kappa κ, lambda λ theo đơn vị, trung bình·micro μ | Công khai |
| [Phần 4](parts/part04.vi.html) | ν ξ ο π | Bậc tự do ν, biến ngẫu nhiên·kỳ vọng ξ, ο không dùng và big O, số pi π cùng ký hiệu giá và tích | Công khai |
| [Phần 5](parts/part05.vi.html) | ρ σ τ υ | Mật độ·hệ số tương quan ρ, độ lệch chuẩn σ và ký hiệu tổng Σ, mômen xoắn·thuế suất τ, so sánh đồng dạng | Công khai |
| [Phần 6](parts/part06.vi.html) | φ χ ψ ω | Tỉ lệ vàng·đường kính bản vẽ φ, chi-bình phương χ², hàm sóng ψ và đơn vị psi, ôm Ω·tốc độ góc ω | Công khai |
| [Phần 7](parts/part07.vi.html) | Bài đặc biệt kết thúc khóa | σ² = Σ(x − μ)² / N, màn hình kết quả AI, ω = 2πf, đọc hàm sản xuất + bài thi kết thúc 10 câu | Công khai |

| [Sổ luyện tập thực chiến](practice/index.vi.html) | Chương cuối | Bốn cảnh phòng marketing (α β ε)·kiểm định chất lượng (κ)·thí nghiệm (λ ω)·thống kê (μ σ), 12 nhiệm vụ được chấm tự động | Công khai |

## Nhân vật

| Nhân vật | Vai trò |
|---|---|
| AbaBot | Giảng viên. Nhanh và tự tin nhưng đôi khi vội vàng |
| Trợ lý Haru | Học viên hỏi nghĩa theo lĩnh vực kỹ thuật·vật lý. Phụ trách các câu hỏi trong hộp công thức |
| Thực tập sinh Sia | Học viên hỏi nghĩa theo lĩnh vực thống kê·kinh tế |
| Thực tập sinh Moa | Học viên chỉ ra những hình dạng dễ nhầm lẫn |
| Tiến sĩ | Người quan sát. Đưa ra các câu hỏi xác nhận |
| Nhà nghiên cứu Ruồi giấm | Phụ trách hoài nghi |

## Cấu trúc thư mục

```
greek_letters_lab/
├── index.html          # 특강 목차 + 24자 전체 표
├── parts/              # part00.html ~ part07.html (빌드 결과)
├── practice/           # 마지막 장 · 실전 연습장 (빌드 결과)
├── assets/chars/       # 캐릭터 그림 (연구실 캐릭터 팩)
├── assets/img/         # 표지·공유 미리보기 그림
├── kg/kgx.js           # 지식 색인·온톨로지 꾸러미 모듈
└── build/
    ├── build.py        # 페이지 조립기: python3 build/build.py
    ├── letters.py      # 24자 기본 자료(이름·영어 이름·소리·대표 뜻·다루는 부)
    ├── parts/pNN.py    # 부마다 문구·대화·퀴즈·시험 자료
    ├── practice_body.html · practice.js   # 실전 연습장
    ├── base.css · extra.css · page.js
```

Nội dung chỉ được ghi trong `build/parts/pNN.py`, và chạy `python3 build/build.py` để tạo lại `index.html` và `parts/*.html`.

## Nguồn và ghi chú

- Điểm xuất phát: infographic “Greek Letters in STEM — Common symbols and their meanings” của @eeanimation. Phần giải thích, ví dụ và bài tập được làm mới.
- Ý nghĩa của ký tự Hy Lạp là quy ước của từng lĩnh vực và có thể khác nhau tùy tài liệu.
- Chi phí quảng cáo·doanh thu·số liệu linh kiện là giá trị ví dụ dùng để luyện tập.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật·thiết lập·hình minh họa © Ahn Sangsun
