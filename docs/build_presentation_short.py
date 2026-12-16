"""Короткая презентация для первой встречи: 6 слайдов.

Запуск:  python docs/build_presentation_short.py
Выход:   docs/presentation_short.pptx
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from build_presentation import (DARK, FIRE, GREY, LIGHT, OK, WATER, WHITE, blank,
                                bullets, footer, header, rect, table, text)

OUT = Path(__file__).resolve().parent / "presentation_short.pptx"
W, H = Inches(13.333), Inches(7.5)


def p(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    return s


def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H

    # 1 — титул
    s = p(prs)
    rect(s, 0, 0, W, H, fill=DARK)
    rect(s, 0, Inches(4.78), W, Inches(0.06), fill=WATER)
    text(s, "Инженерные кадры России · ИКаР-БАС · 2026/27",
         Inches(0.9), Inches(0.85), Inches(11), Inches(0.4), size=14,
         color=RGBColor(0x9F, 0xC5, 0xD8))
    text(s, "Самолёт с бортовым ИИ:\nпоиск людей на воде и очагов пожара",
         Inches(0.9), Inches(1.45), Inches(11.9), Inches(1.9), size=34, bold=True,
         color=WHITE, spacing=1.1)
    text(s, "Главная задача — найти человека в воде за минуты, а не часы",
         Inches(0.9), Inches(3.3), Inches(11.4), Inches(0.5), size=15,
         color=RGBColor(0xD6, 0xE4, 0xEE))
    text(s, "Команда «Guslitron774» · ДТ «Кванториум», Челябинск\n"
            "Партнёр: МЦП «Феникс»",
         Inches(0.9), Inches(3.8), Inches(11.4), Inches(0.9), size=16, color=WHITE)
    for i, chip in enumerate(["Люди на воде", "Лесные пожары", "ИИ на борту"]):
        x = Inches(0.9) + Inches(3.2) * i
        r = rect(s, x, Inches(5.35), Inches(2.95), Inches(0.62), fill=None,
                 line=RGBColor(0x4A, 0x6B, 0x86))
        text(s, chip, x, Inches(5.49), Inches(2.95), Inches(0.4), size=14,
             color=RGBColor(0xD6, 0xE4, 0xEE), align=PP_ALIGN.CENTER)

    # 2 — проблема (вода первая!)
    s = p(prs)
    header(s, "проблема", "Человек в воде — 20 пикселей, счёт идёт на минуты")
    cards = [
        ("С берега не видно", "Человек в воде — маленькое пятно на фоне волны. "
                               "Поиск зависит от внимания наблюдателя.", WATER),
        ("Нет объективной оценки", "На учебных занятиях время обнаружения не "
                                    "фиксируется, результат — «на глаз».", WATER),
        ("Коптер — 20–30 минут", "Малый дрон не покрывает большой район. "
                                  "Пожары ищут долго — очаг уже набрал силу.", FIRE),
    ]
    for i, (t, d, col) in enumerate(cards):
        x = Inches(0.7) + Inches(4.15) * i
        rect(s, x, Inches(2.1), Inches(3.85), Inches(2.9), fill=LIGHT)
        rect(s, x, Inches(2.1), Inches(0.08), Inches(2.9), fill=col)
        text(s, t, x + Inches(0.3), Inches(2.4), Inches(3.3), Inches(0.8),
             size=19, bold=True, color=DARK)
        text(s, d, x + Inches(0.3), Inches(3.2), Inches(3.3), Inches(1.6),
             size=14, color=GREY, spacing=1.15)
    text(s, "Спутник — редкие снимки с крупным пикселем. Наблюдатель — "
            "зависит от погоды. Нужен непрерывный обзор с воздуха.",
         Inches(0.7), Inches(5.4), Inches(12), Inches(0.8), size=16, color=DARK)
    footer(s, 2)

    # 3 — концепт
    s = p(prs)
    header(s, "концепт", "Самолёт даёт время, ИИ — непрерывное внимание")
    boxes = [
        ("Носитель", "Самолётный БПЛА", "Часы в воздухе вместо десятков минут."),
        ("Интеллект", "Две модели", "«Вода»: пловец и плавсредства. «Лес»: "
                                    "дым и огонь (вторая функция)."),
        ("Тревога", "Координаты на землю", "Борт не решает — находит, "
                                           "приоритизирует, передаёт."),
    ]
    for i, (k, t, d) in enumerate(boxes):
        x = Inches(0.7) + Inches(4.15) * i
        rect(s, x, Inches(2.15), Inches(3.85), Inches(2.75), fill=WHITE, line=DARK)
        text(s, k.upper(), x + Inches(0.3), Inches(2.35), Inches(3.2), Inches(0.3),
             size=11, bold=True, color=WATER)
        text(s, t, x + Inches(0.3), Inches(2.7), Inches(3.3), Inches(0.6),
             size=21, bold=True, color=DARK)
        text(s, d, x + Inches(0.3), Inches(3.45), Inches(3.3), Inches(1.2),
             size=14, color=GREY, spacing=1.15)
        if i < 2:
            text(s, "→", x + Inches(3.9), Inches(3.2), Inches(0.4), Inches(0.5),
                 size=28, bold=True, color=WATER)
    rect(s, Inches(0.7), Inches(5.25), Inches(11.9), Inches(0.85), fill=LIGHT)
    text(s, "Работает локально, без интернета. Оператор видит очередь объектов, "
            "а не поток рамок. Есть журнал событий для разбора занятий.",
         Inches(0.95), Inches(5.45), Inches(11.4), Inches(0.5), size=15, color=DARK)
    footer(s, 3)

    # 4 — готовность (вода первая!)
    s = p(prs)
    header(s, "готовность", "Это не идея — модели уже обучены и проверены")
    big = [("97,4%", "кадров с пловцом —\nон обнаружен (1253 из 1286)", WATER),
           ("28 из 29", "воздушных кадров с огнём —\nтревога (29 из 29 при "
                        "пониженном пороге)", OK),
           ("8,5 мс", "на кадр на видеокарте;\n5–10 кадров/с на борту", DARK)]
    for i, (num, cap, col) in enumerate(big):
        x = Inches(0.7) + Inches(4.15) * i
        text(s, num, x, Inches(2.15), Inches(3.8), Inches(1.0), size=44,
             bold=True, color=col)
        text(s, cap, x, Inches(3.2), Inches(3.7), Inches(1.0), size=14,
             color=GREY, spacing=1.2)
    bullets(s, ["Проверка на данных, которых модели не видели: вода — отложенная "
                "часть SeaDronesSee, огонь — независимый набор D-Fire.",
                "Код, конфигурации и отчёты открыты — результат можно "
                "воспроизвести и проверить.",
                "Тревога подтверждается 3 кадрами из 5 — а не одним кадром."],
            Inches(0.7), Inches(4.55), Inches(11.9), size=15, gap=0.55)
    footer(s, 4)

    # 5 — триаж (новый слайд вместо "что нужно")
    s = p(prs)
    header(s, "триаж", "Оператор получает очередь, а не сто точек")
    left = ["Дрейфует — не гребёт к безопасности", "Далеко от лодок — рядом никого",
            "Долго в воде — время работает против"]
    for i, t in enumerate(left):
        yy = Inches(2.05) + Inches(0.85) * i
        rect(s, Inches(0.7), yy, Inches(5.3), Inches(0.7), fill=LIGHT)
        text(s, f"+1   {t}", Inches(0.95), yy + Inches(0.15), Inches(4.9), Inches(0.45),
             size=15, color=DARK)
    text(s, "Приоритет = сумма признаков\n(0…3)", Inches(0.7), Inches(4.7),
         Inches(5.3), Inches(0.9), size=15, bold=True, color=DARK, spacing=1.15)
    rect(s, Inches(6.5), Inches(2.05), Inches(6.1), Inches(3.55), fill=WHITE, line=WATER)
    text(s, "Очередь у оператора", Inches(6.8), Inches(2.25), Inches(5.5), Inches(0.4),
         size=13, bold=True, color=WATER)
    rows = [("1", "пловец · дрейф, до лодки 460 px, 61 кадр", "3"),
            ("2", "пловец · в воде 633 кадра", "2"),
            ("3", "лодка · стоит на месте — проверить", "—")]
    for i, (rank, desc, score) in enumerate(rows):
        yy = Inches(2.75) + Inches(0.85) * i
        text(s, rank, Inches(6.8), yy, Inches(0.4), Inches(0.4), size=18, bold=True, color=DARK)
        text(s, desc, Inches(7.3), yy, Inches(4.3), Inches(0.5), size=13, color=GREY)
        text(s, score, Inches(11.7), yy, Inches(0.6), Inches(0.4), size=18,
             bold=True, color=FIRE, align=PP_ALIGN.RIGHT)
    text(s, "Проверено на видео: одиночный пловец удерживается одним треком 433 "
            "кадра и выходит в верх очереди.",
         Inches(0.7), Inches(5.85), Inches(12), Inches(0.6), size=14, color=GREY)
    footer(s, 5)

    # 6 — контакты
    s = p(prs)
    rect(s, 0, 0, W, H, fill=DARK)
    text(s, "Спасибо за внимание", Inches(0.9), Inches(1.6), Inches(11),
         Inches(1.0), size=40, bold=True, color=WHITE)
    text(s, "Готовы показать работу на ваших кадрах.", Inches(0.9),
         Inches(2.8), Inches(11), Inches(0.6), size=18,
         color=RGBColor(0xD6, 0xE4, 0xEE))
    rect(s, Inches(0.9), Inches(3.7), Inches(11.5), Inches(0.04), fill=WATER)
    text(s, "Команда «Guslitron774» · ДТ «Кванториум», Челябинск\n"
            "Казаков Кирилл, капитан · [телефон / e-mail]\n"
            "Репозиторий: [ССЫЛКА]",
         Inches(0.9), Inches(4.1), Inches(11.5), Inches(1.6), size=16,
         color=WHITE, spacing=1.4)

    prs.save(OUT)
    print("OK ->", OUT, "| слайдов:", len(prs.slides))


if __name__ == "__main__":
    build()
