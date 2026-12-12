#!/usr/bin/env python3
"""오늘의 핫딜존 OG 이미지(1200x630) 생성기.

  python3 make_og.py

assets/og-hotdeal-zone.jpg 를 새로 만듭니다. 상품 사진은 assets/ 안의 파일을 그대로 씁니다.
"""
from __future__ import annotations

import pathlib

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ASSETS / "og-hotdeal-zone.jpg"
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

W, H = 1200, 630
BG_DARK = (18, 14, 12)
EMBER = (255, 78, 23)


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT, size)


def background() -> Image.Image:
    """어두운 바탕에 왼쪽 위에서 번지는 주황 불빛."""
    base = Image.new("RGB", (W, H), BG_DARK)
    glow = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(glow)
    # 큰 불빛 두 덩어리
    d.ellipse((-420, -520, 780, 520), fill=210)
    d.ellipse((520, 300, 1420, 1180), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(110))
    ember = Image.new("RGB", (W, H), EMBER)
    hot = Image.new("RGB", (W, H), (255, 140, 70))
    base = Image.composite(hot, base, glow.point(lambda v: max(0, v - 110)))
    base = Image.composite(ember, base, glow)
    return base


def text(d: ImageDraw.ImageDraw, xy, s, size, fill, bold=0, spacing=0):
    if spacing:
        # 자간 흉내: 글자를 한 자씩 그린다.
        x, y = xy
        f = font(size)
        for ch in s:
            d.text((x, y), ch, font=f, fill=fill, stroke_width=bold, stroke_fill=fill)
            x += d.textlength(ch, font=f) + spacing
        return
    d.text(xy, s, font=font(size), fill=fill, stroke_width=bold, stroke_fill=fill)


def rounded(img: Image.Image, radius: int) -> Image.Image:
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.size[0] - 1, img.size[1] - 1), radius, fill=255)
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def tile(photo: pathlib.Path, size: int, pad: int = 14) -> Image.Image:
    """흰 카드 위에 상품 사진을 정사각으로 담는다."""
    card = Image.new("RGBA", (size, size), (255, 255, 255, 255))
    inner = size - pad * 2
    im = Image.open(photo).convert("RGB")
    im = im.resize((inner, inner), Image.LANCZOS)
    card.paste(im, (pad, pad))
    return rounded(card, 30)


def main() -> int:
    bg = background().convert("RGBA")
    # 왼쪽 글자 영역만 살짝 어둡게 (오른쪽으로 부드럽게 사라지게)
    grad = Image.new("L", (W, 1), 0)
    for x in range(W):
        if x < 620:
            grad.putpixel((x, 0), 78)
        elif x < 900:
            grad.putpixel((x, 0), int(78 * (900 - x) / 280))
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shade.putalpha(grad.resize((W, H)))
    bg = Image.alpha_composite(bg, shade)
    d = ImageDraw.Draw(bg)

    # 상단 배지
    badge = "HOT DEAL ZONE · 매일 업데이트"
    bw = d.textlength(badge, font=font(21)) + 44
    d.rounded_rectangle((64, 60, 64 + bw, 104), 22, fill=(0, 0, 0, 120), outline=(255, 255, 255, 70), width=2)
    text(d, (86, 71), badge, 21, (255, 236, 226))

    # 제목
    text(d, (60, 134), "오늘의 핫딜존", 78, (255, 255, 255), bold=2)
    # 제목 밑 포인트 라인
    d.rounded_rectangle((64, 240, 64 + 236, 250), 5, fill=(255, 244, 235))

    # 부제
    text(d, (64, 292), "요즘 난리난 유행템만 모았어요", 34, (255, 214, 190), bold=1)
    text(d, (64, 368), "영상에서 본 [01]~[05] 번호로 바로 찾기", 25, (255, 255, 255, 200))
    text(d, (64, 418), "겨울템 · 자취꿀템 · 캐릭터 굿즈", 23, (255, 255, 255, 150))

    # 하단 주소
    text(d, (64, 546), "ma9027-svg.github.io/lmin-tips-links", 20, (255, 255, 255, 120))

    # 상품 콜라주 (2x2)
    picks = [
        ("chiikawa-cloud-moodlight.jpg", 720, 96),
        ("haruon-hotpack-40.jpg", 946, 96),
        ("woody-neckwarmer-1plus1.jpg", 720, 322),
        ("speedy-handwarmer.jpg", 946, 322),
    ]
    for name, x, y in picks:
        p = ASSETS / name
        if not p.exists():
            continue
        card = tile(p, 214)
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((x + 4, y + 12, x + 218, y + 226), 30, fill=(0, 0, 0, 90))
        bg = Image.alpha_composite(bg, shadow.filter(ImageFilter.GaussianBlur(14)))
        bg.alpha_composite(card, (x, y))
    d = ImageDraw.Draw(bg)

    # 오른쪽 위 리본
    d.rounded_rectangle((946, 44, 1160, 92), 24, fill=EMBER)
    text(d, (972, 55), "요즘 유행템", 24, (255, 255, 255), bold=1)

    bg.convert("RGB").save(OUT, "JPEG", quality=88, optimize=True, progressive=True)
    print(OUT, Image.open(OUT).size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
