from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


OUT = Path(__file__).resolve().parent / "Sunnys_Learning_Math_Percent_Integer_200_Problems.pdf"
W, H = A4
M = 10 * mm
NAVY = colors.HexColor("#10233F")
TEAL = colors.HexColor("#168F83")
INK = colors.HexColor("#142033")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#BFD0CE")
PALE = colors.HexColor("#F1F8F6")

pdfmetrics.registerFont(TTFont("Book", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("BookBold", r"C:\Windows\Fonts\arialbd.ttf"))


PERCENT_TO_DECIMAL = [
    "4.5%", "7.2%", "9.8%", "12.5%", "14.4%", "16.8%", "18.3%", "21.6%", "23.7%", "25.5%",
    "27.4%", "29.9%", "31.2%", "33.8%", "35.6%", "37.5%", "39.4%", "41.7%", "43.2%", "45.5%",
    "47.8%", "49.6%", "51.3%", "53.9%", "55.2%", "57.6%", "59.5%", "61.4%", "63.7%", "65.8%",
    "67.2%", "69.9%", "71.5%", "73.4%", "75.6%", "77.8%", "79.3%", "81.7%", "83.5%", "85.4%",
    "87.6%", "89.2%", "91.8%", "93.5%", "95.7%", "97.4%", "102.5%", "115.8%", "127.5%", "145.6%",
]

DECIMAL_TO_PERCENT = [
    "0.035", "0.048", "0.072", "0.095", "0.125", "0.144", "0.168", "0.183", "0.216", "0.237",
    "0.255", "0.274", "0.299", "0.312", "0.338", "0.356", "0.375", "0.394", "0.417", "0.432",
    "0.455", "0.478", "0.496", "0.513", "0.539", "0.552", "0.576", "0.595", "0.614", "0.637",
    "0.658", "0.672", "0.699", "0.715", "0.734", "0.756", "0.778", "0.793", "0.817", "0.835",
    "0.854", "0.876", "0.892", "0.918", "0.935", "0.957", "1.025", "1.158", "1.275", "1.456",
]


def negative_expressions():
    a = [7, 12, 18, 25, 31, 44, 53, 66, 72, 89, 15, 28, 37, 49, 58, 64, 76, 83, 95, 106,
         11, 23, 35, 47, 59, 68, 74, 87, 99, 112, 14, 27, 39, 52, 63, 75, 88, 97, 108, 121,
         16, 29, 43, 56, 69, 81, 94, 107, 119, 132]
    b = [3, 8, 14, 9, 17, 26, 21, 35, 48, 57, 22, 13, 29, 34, 41, 52, 33, 67, 78, 49,
         6, 19, 24, 38, 45, 31, 62, 54, 73, 85, 11, 32, 27, 46, 58, 39, 71, 66, 92, 77,
         25, 18, 37, 44, 53, 69, 82, 91, 103, 116]
    patterns = []
    for i, (x, y) in enumerate(zip(a, b)):
        if i % 4 == 0:
            patterns.append(f"(-{x}) + (-{y})")
        elif i % 4 == 1:
            patterns.append(f"(-{x}) - (-{y})")
        elif i % 4 == 2:
            patterns.append(f"(-{x}) + {y}")
        else:
            patterns.append(f"{x} - (-{y})")
    return patterns


def positive_parentheses_expressions():
    a = [18, 27, 35, 46, 58, 63, 74, 86, 95, 108, 22, 39, 47, 56, 69, 78, 84, 97, 115, 126,
         14, 31, 43, 52, 67, 73, 89, 102, 118, 135, 25, 38, 49, 61, 76, 88, 94, 109, 123, 147,
         16, 33, 45, 57, 71, 82, 99, 114, 128, 156]
    b = [7, 12, 19, 24, 33, 41, 52, 65, 78, 91, 35, 28, 54, 17, 72, 49, 96, 63, 87, 138,
         9, 44, 26, 68, 51, 85, 37, 119, 74, 142, 13, 46, 58, 29, 83, 62, 107, 55, 136, 98,
         21, 48, 67, 34, 92, 75, 111, 89, 143, 127]
    return [f"(+{x}) {'+' if i % 2 == 0 else '-'} (+{y})" for i, (x, y) in enumerate(zip(a, b))]


SECTIONS = [
    ("Percent to Decimal", "Divide by 100. Move the decimal point two places left.",
     [f"{v} =" for v in PERCENT_TO_DECIMAL]),
    ("Decimal to Percent", "Multiply by 100. Move the decimal point two places right.",
     [f"{v} =" for v in DECIMAL_TO_PERCENT]),
    ("Adding and Subtracting Negative Integers", "Use the signs carefully. Simplify each expression.",
     [f"{v} =" for v in negative_expressions()]),
    ("Positive Integers Written in Parentheses", "Each number is positive. Simplify each expression.",
     [f"{v} =" for v in positive_parentheses_expressions()]),
]


def header(c, title, instruction, page):
    c.setFillColor(NAVY)
    c.setFont("BookBold", 19)
    c.drawString(M, H - 14 * mm, title)
    c.setFillColor(MUTED)
    c.setFont("Book", 10.5)
    c.drawString(M, H - 21 * mm, instruction)
    c.setStrokeColor(TEAL)
    c.setLineWidth(2)
    c.line(M, H - 25 * mm, W - M, H - 25 * mm)
    c.setFillColor(MUTED)
    c.setFont("Book", 8)
    c.drawString(M, 5 * mm, "SUNNY'S LEARNING MATH | PERCENT AND INTEGER PRACTICE")
    c.drawRightString(W - M, 5 * mm, f"{page} / 20")


def problem(c, number, expression, x, y, w, h, kind):
    c.setFillColor(colors.white)
    c.setStrokeColor(LINE)
    c.setLineWidth(0.8)
    c.roundRect(x, y - h, w, h, 3 * mm, fill=1, stroke=1)
    c.setFillColor(TEAL)
    c.roundRect(x, y - 8 * mm, w, 8 * mm, 3 * mm, fill=1, stroke=0)
    c.rect(x, y - 8 * mm, w, 3 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("BookBold", 10.5)
    c.drawString(x + 4 * mm, y - 5.4 * mm, f"QUESTION {number}")

    c.setFillColor(INK)
    c.setFont("BookBold", 16 if kind < 2 else 15)
    c.drawString(x + 5 * mm, y - 18 * mm, expression)
    if kind == 0:
        c.setFont("Book", 14)
        c.drawRightString(x + w - 5 * mm, y - 18 * mm, "decimal")
    elif kind == 1:
        c.setFont("BookBold", 16)
        c.drawRightString(x + w - 5 * mm, y - 18 * mm, "%")

    c.setStrokeColor(colors.HexColor("#8CA5A2"))
    c.setLineWidth(0.8)
    c.line(x + 5 * mm, y - 29 * mm, x + w - 5 * mm, y - 29 * mm)


def main():
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle("Sunny's Learning Math - Percent and Integer Practice - 200 Problems")
    c.setAuthor("Sunny's Learning Math")
    page = 1
    global_number = 1
    gap_x, gap_y = 5 * mm, 5 * mm
    top, bottom = H - 31 * mm, 12 * mm
    card_w = (W - 2 * M - gap_x) / 2
    card_h = (top - bottom - 4 * gap_y) / 5

    for kind, (title, instruction, items) in enumerate(SECTIONS):
        assert len(items) == 50
        for chunk in range(5):
            header(c, title, instruction, page)
            for local, expression in enumerate(items[chunk * 10:(chunk + 1) * 10]):
                col, row = local % 2, local // 2
                x = M + col * (card_w + gap_x)
                y = top - row * (card_h + gap_y)
                problem(c, global_number, expression, x, y, card_w, card_h, kind)
                global_number += 1
            c.showPage()
            page += 1
    assert global_number == 201
    c.save()
    print(OUT)


if __name__ == "__main__":
    main()
