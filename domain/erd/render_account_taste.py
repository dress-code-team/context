"""계정·웨딩홀·취향 탐색 ERD를 생성한다. 맑은 고딕, Consolas, Pillow가 필요하다."""

import math
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SCALE = 1.6
INK = "#152e42"
MUTED = "#435c69"
LINE = "#517284"
BG = "#f5f7f6"
NAVY = "#143347"
TEAL = "#096b64"
BERRY = "#844965"
GOLD = "#885e26"


@lru_cache(None)
def font(size, bold=False, mono=False):
    if mono:
        name = "consolab" if bold else "consola"
    else:
        name = "malgunbd" if bold else "malgun"
    return ImageFont.truetype(f"{name}.ttf", round(size * SCALE))


def pt(coords):
    return tuple(round(v * SCALE) for v in coords)


def render():
    image = Image.new("RGB", pt((1280, 885)), BG)
    draw = ImageDraw.Draw(image)

    def text(x, y, value, size=16, color=INK, bold=False, mono=False):
        draw.text(
            pt((x, y)), value, font=font(size, bold, mono), fill=color, anchor="lt"
        )

    def card(x, y, w, title, caption, rows, color=TEAL):
        h = 78 + 29 * len(rows)
        draw.rounded_rectangle(
            pt((x, y, x + w, y + h)),
            radius=round(10 * SCALE),
            fill="white",
            outline="#bbcdce",
            width=2,
        )
        draw.rectangle(pt((x + 1, y + 12, x + 5, y + h - 12)), fill=color)
        text(x + 15, y + 13, title, 22, color, bold=True, mono=True)
        text(x + 15, y + 44, caption, 15, MUTED)
        draw.line(
            [pt((x + 15, y + 66)), pt((x + w - 15, y + 66))], fill="#d3dfe0", width=2
        )
        for i, row in enumerate(rows):
            if draw.textlength(row, font=font(15, mono=True)) > (w - 30) * SCALE:
                raise ValueError(f"{title}의 너비를 초과한 행: {row}")
            text(x + 15, y + 76 + i * 29, row, 15, mono=True)

    def relation(coords, label_x, label_y, count):
        draw.line(
            [pt(p) for p in coords], fill=LINE, width=round(2.3 * SCALE), joint="curve"
        )
        x, y = coords[-1]
        a, b = coords[-2]
        angle = math.atan2(y - b, x - a)
        points = [(x, y)] + [
            (x - 11 * math.cos(angle + t), y - 11 * math.sin(angle + t))
            for t in (0.45, -0.45)
        ]
        draw.polygon([pt(p) for p in points], fill=LINE)
        text(label_x, label_y, count, 14, MUTED, bold=True)

    draw.rectangle(pt((0, 0, 1280, 111)), fill=NAVY)
    text(38, 17, "계정 · 웨딩홀 · 취향 탐색", 32, "white", bold=True)
    text(
        39,
        69,
        "Google 계정 한 개에 선택 입력인 웨딩홀과 이미지별 탐색 평가를 연결한다.",
        17,
        "#d7e9e9",
    )

    card(
        38,
        287,
        340,
        "users",
        "Member  ·  계정과 표시 설정",
        [
            "PK user_id",
            "UQ auth_subject",
            "nickname, terminology_enabled",
            "next_fitting_no",
        ],
    )
    card(
        534,
        133,
        326,
        "auth_sessions",
        "Auth  ·  로그인 세션",
        ["PK session_id", "FK user_id", "UQ refresh_digest", "expires_at"],
        GOLD,
    )
    card(
        534,
        361,
        326,
        "user_halls",
        "Hall  ·  사용자별 웨딩홀",
        ["PK/FK user_id", "mood, size, name?"],
        GOLD,
    )
    card(
        534,
        551,
        326,
        "taste_feedback",
        "Taste  ·  이미지별 호불호",
        [
            "PK feedback_id",
            "UQ (user_id, design_id)",
            "FK user_id, FK design_id",
            "preference, updated_at",
        ],
        BERRY,
    )
    card(
        970,
        557,
        270,
        "dress_designs",
        "Design  ·  공유되는 탐색 이미지",
        ["PK design_id", "kind = CURATED"],
    )
    relation([(378, 330), (442, 330), (442, 208), (534, 208)], 458, 184, "0..N")
    relation([(378, 390), (452, 390), (452, 422), (534, 422)], 461, 398, "0..1")
    relation([(378, 440), (432, 440), (432, 616), (534, 616)], 457, 593, "0..N")
    relation([(970, 628), (860, 628)], 885, 604, "0..N")

    text(40, 595, "저장 단위", 18, TEAL, bold=True)
    text(40, 627, "홀을 건너뛰면 행이 생기지 않는다.", 16, MUTED)
    text(40, 655, "같은 이미지에 다시 평가하면", 16, MUTED)
    text(40, 683, "기존 선호 한 건을 갱신한다.", 16, MUTED)

    draw.line([pt((38, 830)), pt((1242, 830))], fill="#c0cecf", width=2)
    text(38, 848, "관계선  부모 → 자식   ·   숫자는 부모 한 건당 자식 수", 15, MUTED)
    text(
        633, 848, "PK 기본키   ·   FK 외래키   ·   UQ 고유키   ·   ? 선택값", 15, MUTED
    )
    return image


if __name__ == "__main__":
    render().save(Path(__file__).with_name("account-taste.png"), optimize=True)
