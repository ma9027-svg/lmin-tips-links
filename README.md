# 🔥 오늘의 핫딜존 · 요즘 난리난 유행템 (링크 페이지)

유튜브 채널 [@오늘의1분꿀팁-r2g](https://www.youtube.com/@오늘의1분꿀팁-r2g) 프로필에 거는 링크 페이지입니다.
GitHub Pages로 배포됩니다: **https://ma9027-svg.github.io/lmin-tips-links/**

영상·스레드에서 소개한 템을 모아두고, **영상에서 본 번호([01]~[05])로 바로 찾아** 쿠팡으로 보내는 핫딜 허브입니다.
2026-12-12에 「오늘의 핫딜존」 컨셉으로 개편했습니다 — 번호 검색, `[전체 / 🔥 요즘 유행템 / ❄️ 겨울템 / 🏠 자취꿀템]` 필터 탭, 카드마다 큰 CTA 버튼.

## 구조

```
index.html      화면 (items.json을 읽어 카드를 그림)
items.json      꿀템 목록 — 여기만 고치면 됩니다
assets/         상품 이미지, 파비콘, OG 이미지(og-hotdeal-zone.jpg)
make_og.py      OG 이미지 다시 뽑는 스크립트 (python3 make_og.py)
heating/        겨울 난방비 절약 계산기 (단일 HTML, 외부 라이브러리 없음)
heating/guide/  계산기 사용법·절약 3가지·꿀템 안내 글 (검색 유입용)
margin/         셀러 마진·수수료 계산기 (단일 HTML, 외부 라이브러리 없음)
robots.txt      검색 로봇 허용 + sitemap 위치 안내
sitemap.xml     검색엔진에 알릴 페이지 목록 (메인·/margin/·/heating/·/heating/guide/)
```

## 번호·카테고리 규칙

- 영상·댓글에서 안내한 번호는 `items.json`의 **`no`** 필드에 숫자로 넣습니다(`5` → 카드에 `[05]`, `[05번]`으로 표시).
  `[01]~[05]` 번호는 영상 설명·댓글에 이미 노출됐으니 **바꾸지 마세요**. 새 영상은 `[06]`, `[07]`처럼 이어서 답니다.
- 카테고리는 **`category`** 필드에 `trend`(🔥 요즘 유행템) · `winter`(❄️ 겨울템) · `home`(🏠 자취꿀템) 중 하나를 넣습니다.
  필드가 없거나 다른 값이면 `trend`로 처리되니, 새 템을 넣을 때 빠뜨려도 화면은 깨지지 않습니다.
- `tag`는 카드에 작게 붙는 출처 표시(`12/12 꿀템 · 쿠파스 편` 등)입니다. 없으면 예전 `badge` 값을 씁니다.
- 첫 번째 카드(목록 맨 위)가 큰 대표 카드로 나옵니다. **가장 최근 템을 맨 위에** 넣으세요.
- `note`는 `19% 할인 · 상품평 53개`처럼 쓰면 맨 앞 `% 할인`이 자동으로 빼서 빨간 할인 배지로 보여 줍니다.

## 검색 노출(SEO)

- 두 페이지 headline에 title·description·keywords·canonical·OG·Twitter 카드와 JSON-LD 구조화 데이터가 들어 있습니다.
- 새 페이지를 추가하면 `sitemap.xml`에 `<url>`을 추가하고 해당 `<lastmod>`를 갱신하세요. 메인·계산기 내용을 고칠 때도 `lastmod`를 바꿔 주면 됩니다.
- 사이트맵 제출은 Google Search Console과 네이버 서치어드바이저에서 `sitemap.xml` 주소를 등록하면 됩니다.

## 겨울 난방비 절약 계산기 (`/heating/`)

https://ma9027-svg.github.io/lmin-tips-links/heating/ — 쇼츠에서 유입을 받는 계산기 페이지입니다.

- 입력: 월 평균 난방비, 실내 설정 온도(18~26°C), 외출 시 보일러 습관, 창문·문풍지 단열 상태
- 계산: 한국에너지공단 권장 기준(적정 20°C, 1°C당 약 7% 절감) + 외출 습관·단열 보강 항목을 더해 절감률을 내고 최대 40%까지만 반영합니다.
  가중치·상한은 `heating/index.html`의 `BASE_TEMP`, `PCT_PER_DEG`, `HABIT`, `INSUL`, `CAP` 변수에서 바꿉니다.
- 겨울 4개월(12~3월) 절약액은 월 절약액 × 4로 계산합니다.
- 하단 광고 영역은 `<template id="adsense-sample">`의 코드를 `div.ad-slot` 자리에 붙이면 됩니다(승인 후).
- 추천 꿀템 3종의 링크·가격은 `heating/index.html`의 `.items` 블록에 직접 적혀 있습니다. 가격이 바뀌면 그 부분만 수정하세요.

## 난방비 절약 가이드 (`/heating/guide/`)

https://ma9027-svg.github.io/lmin-tips-links/heating/guide/ — 검색 유입용 긴 글(Article + FAQ 구조화 데이터)입니다.
네이버 블로그에 쓰려던 원고(`work/blog/heating-post.md`)를 웹용으로 다시 쓴 것으로, 계산기로 연결되는 CTA와 꿀템 3종 링크가 들어 있습니다.
OG 이미지는 `assets/heating-guide-og.png`(1200×630)이고, 본문 계산 결과 예시는 `assets/heating-guide-calc.jpg`입니다.

## 셀러 마진·수수료 계산기 (`/margin/`)

https://ma9027-svg.github.io/lmin-tips-links/margin/ — 쿠팡·스마트스토어 셀러용 수수료 마진 계산기입니다.

- 입력: 판매 채널(쿠팡/스마트스토어/직접 입력), 쿠팡 카테고리 또는 네이버 유입 경로·매출 등급, 판매가, 상품 원가, 고객 배송비, 내 택배비, 포장비, 광고비, 부가세 포함 여부
- 계산: 수수료(쿠팡은 카테고리 요율 ×1.1, 스마트스토어는 판매수수료 3%/1% + 네이버페이 등급 요율)와 고정비, 부가세(판매가/11)를 빼고 건당 순이익·마진율을 냅니다. 손익분기 판매가와 마진 20% 필요 판매가는 이분탐색으로 구합니다.
- 요율 데이터는 `margin/index.html`의 `COUPANG`, `NAVER_GRADE` 배열에서 바꿉니다. 요율이 바뀌면 배열 값과 페이지 하단 출처 문구의 날짜를 함께 고치세요.
- 상품 링크·가격은 `.items` 블록에 직접 적혀 있습니다.

## 새 꿀템 추가하는 법

`items.json`의 `items` 배열 **맨 위**에 한 덩어리를 붙이고 `updated` 날짜를 바꾼 뒤 push하면 끝입니다.

```json
{
  "id": "상품-짧은-이름",
  "no": 6,
  "category": "trend",
  "badge": "12/13 꿀템 [06]",
  "tag": "12/13 꿀템 · 쿠파스 편",
  "title": "상품 정식 이름",
  "price": "9,900원",
  "note": "50% 할인 · 특징 · 특징",
  "image": "assets/상품이미지.jpg",
  "url": "https://link.coupang.com/a/XXXX",
  "added": "2026-12-13",
  "active": true
}
```

- 이미지는 가로 720px 정도 JPEG(품질 84, progressive)로 `assets/`에 넣습니다.
- `"active": false`로 두면 화면에서 잠시 숨겨집니다(지우지 않고 내리기).
- 쿠팡 파트너스 링크(`link.coupang.com/a/...`)는 `target="_blank" rel="noopener noreferrer"`로 열립니다.

도우미 스크립트:

```bash
python3 add_item.py --title "상품명" --price "9,900원" --note "50% 할인 · 무선" \
  --badge "12/13 꿀템 [06]" --tag "12/13 꿀템 · 쿠파스 편" --no 6 --category trend \
  --url "https://link.coupang.com/a/XXXX" --image work/shorts/coupang/img/foo.jpg --id foo
git add -A && git commit -m "add: 상품명" && git push
```

- `--no`에 영상에서 안내할 번호를 넣으면 카드에 `[06]`으로 뜨고, 상단 번호 칩·번호 검색에도 자동으로 들어갑니다.
- `--category`는 `trend` · `winter` · `home` 중 하나입니다.

## 꼭 지킬 것

- 모든 페이지에 **쿠팡 파트너스 대가성 문구**를 유지합니다 (메인은 상단·하단 두 곳):
  `이 페이지는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.`
  (`이 포스팅은 …` 형태도 같은 뜻으로 인정됩니다. 문구를 빼거나 흐리게 숨기지 마세요.)
- 가격은 소개 시점 기준임을 하단에 표시합니다.
- 공개 저장소이므로 개인정보(주소·전화번호·계정)를 커밋하지 않습니다.
