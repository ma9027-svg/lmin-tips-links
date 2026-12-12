#!/usr/bin/env python3
"""items.json 맨 위에 새 꿀템을 추가하는 도우미.

사용 예:
  python3 add_item.py --title "Ylians 보풀제거기" --price "13,990원" \
      --note "85% 할인 · 5단 조절" --badge "12월 겨울 꿀템 #1" \
      --url https://link.coupang.com/a/xxxx --image ../../work/shorts/coupang/img/foo.jpg \
      --id ylians-ym15 --no 6 --category trend

이미지 경로를 주면 720px JPEG로 리사이즈해 assets/<id>.jpg 로 저장합니다.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
ITEMS = ROOT / "items.json"
ASSETS = ROOT / "assets"
PQ = "이 페이지는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."
CATS = ("trend", "winter", "home")
LINK_RE = re.compile(r"^https://link\.coupang\.com/a/[A-Za-z0-9]+$")


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s or "item"


def add_image(src: pathlib.Path, item_id: str) -> str:
    from PIL import Image, ImageOps  # Pillow is available in the work environment

    ASSETS.mkdir(exist_ok=True)
    out_name = f"{item_id}.jpg"
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    w = 720
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(ASSETS / out_name, "JPEG", quality=84, optimize=True, progressive=True)
    return f"assets/{out_name}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True)
    ap.add_argument("--url", required=True, help="쿠팡 파트너스 링크 (https://link.coupang.com/a/...)")
    ap.add_argument("--price", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--badge", default="")
    ap.add_argument("--tag", default="", help="카드에 작게 붙는 출처 표시 (예: 12/13 꿀템 · 쿠파스 편)")
    ap.add_argument("--no", dest="no", default="", help="영상 번호 (예: 6 → 카드에 [06])")
    ap.add_argument("--category", default="trend", choices=CATS,
                    help="trend(🔥 요즘 유행템) · winter(❄️ 겨울템) · home(🏠 자취꿀템)")
    ap.add_argument("--id", default="")
    ap.add_argument("--image", default="", help="로컬 이미지 경로(선택)")
    args = ap.parse_args()

    url = args.url.strip()
    if not LINK_RE.match(url):
        print(f"쿠팡 파트너스 링크 형식이 아닙니다: {url}", file=sys.stderr)
        return 2

    data = json.loads(ITEMS.read_text(encoding="utf-8"))
    items = data.setdefault("items", [])

    item_id = args.id.strip() or slugify(args.title)[:40]
    if any(it.get("id") == item_id for it in items):
        print(f"이미 같은 id가 있습니다: {item_id}", file=sys.stderr)
        return 3

    image = args.image.strip()
    if image:
        src = pathlib.Path(image).expanduser()
        if not src.is_absolute():
            src = (pathlib.Path.cwd() / src).resolve()
        if not src.exists():
            print(f"이미지 파일이 없습니다: {src}", file=sys.stderr)
            return 4
        image = add_image(src, item_id)

    no = args.no.strip()
    if no:
        digits = re.sub(r"[^0-9]", "", no)
        if not digits:
            print(f"번호는 숫자로 주세요: {no}", file=sys.stderr)
            return 5
        no = int(digits)

    today = dt.date.today().isoformat()
    item = {
        "id": item_id,
        "no": no if no != "" else None,
        "category": args.category,
        "badge": args.badge.strip(),
        "tag": args.tag.strip(),
        "title": args.title.strip(),
        "price": args.price.strip(),
        "note": args.note.strip(),
        "image": image,
        "url": url,
        "added": today,
        "active": True,
    }
    if item["no"] is None:
        item.pop("no")
    items.insert(0, item)
    data["updated"] = today
    ITEMS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(item, ensure_ascii=False, indent=2))
    print("\n쿠팡 파트너스 문구가 index.html에 그대로 있는지 확인하세요:")
    print(" ", PQ)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
