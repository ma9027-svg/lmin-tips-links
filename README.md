# 오늘의 1분 꿀팁 · 꿀템 모음 링크 페이지

유튜브 채널 [@오늘의1분꿀팁-r2g](https://www.youtube.com/@오늘의1분꿀팁-r2g) 프로필에 거는 링크 페이지입니다.
GitHub Pages로 배포됩니다: **https://ma9027-svg.github.io/1min-tips-links/**

## 구조

```
index.html      화면 (items.json을 읽어 카드를 그림)
items.json      꿀템 목록 — 여기만 고치면 됩니다
assets/         상품 이미지, 파비콘, OG 이미지
```

## 새 꿀템 추가하는 법

`items.json`의 `items` 배열 **맨 위**에 한 덩어리를 붙이고 `updated` 날짜를 바꾼 뒤 push하면 끝입니다.

```json
{
  "id": "상품-짧은-이름",
  "badge": "12월 겨울 꿀템 #2",
  "title": "상품 정식 이름",
  "price": "9,900원",
  "note": "50% 할인 · 특징 · 특징",
  "image": "assets/상품이미지.jpg",
  "url": "https://link.coupang.com/a/XXXX",
  "added": "2026-12-06",
  "active": true
}
```

- 이미지는 가로 720px 정도 JPEG(품질 84, progressive)로 `assets/`에 넣습니다.
- `"active": false`로 두면 화면에서 잠시 숨겨집니다(지우지 않고 내리기).
- 쿠팡 파트너스 링크(`link.coupang.com/a/...`)는 `target="_blank" rel="noopener noreferrer"`로 열립니다.

도우미 스크립트:

```bash
python3 add_item.py --title "상품명" --price "9,900원" --note "50% 할인 · 무선" \
  --badge "12월 겨울 꿀템 #2" --url "https://link.coupang.com/a/XXXX" \
  --image work/shorts/coupang/img/foo.jpg --id foo
git add -A && git commit -m "add: 상품명" && git push
```

## 꼭 지킬 것

- 모든 페이지에 **쿠팡 파트너스 대가성 문구**를 유지합니다:
  `이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.`
- 가격은 소개 시점 기준임을 하단에 표시합니다.
- 공개 저장소이므로 개인정보(주소·전화번호·계정)를 커밋하지 않습니다.
