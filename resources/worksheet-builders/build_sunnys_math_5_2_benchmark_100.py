from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


OUT = Path(__file__).resolve().parent / "Sunnys_Learning_Math_5.2_Benchmark_Percentages_100_Problems.pdf"
W, H = A4
M = 10 * mm
NAVY = colors.HexColor("#10233F")
TEAL = colors.HexColor("#168F83")
INK = colors.HexColor("#142033")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#BED0CD")
PALE = colors.HexColor("#F2F8F7")

pdfmetrics.registerFont(TTFont("Book", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("BookBold", r"C:\Windows\Fonts\arialbd.ttf"))

# The sequence rises gradually from friendly multiples to mixed values whose
# 5% and 2% answers include decimals. Every number is unique.
VALUES = [
    20, 40, 60, 80, 100, 120, 140, 160, 180, 200,
    50, 150, 250, 350, 450, 550, 650, 750, 850, 950,
    24, 36, 48, 72, 84, 96, 108, 132, 144, 168,
    25, 45, 65, 85, 125, 145, 165, 185, 225, 245,
    210, 230, 270, 290, 310, 330, 370, 390, 410, 430,
    75, 175, 275, 375, 475, 575, 675, 775, 875, 975,
    112, 128, 136, 152, 164, 176, 188, 212, 224, 236,
    264, 288, 312, 336, 364, 388, 412, 436, 464, 488,
    27, 43, 59, 67, 93, 117, 139, 157, 183, 219,
    247, 263, 281, 317, 349, 373, 421, 467, 523, 687,
]
assert len(VALUES) == 100 and len(set(VALUES)) == 100


def header(c, page):
    c.setFillColor(NAVY)
    c.setFont("BookBold", 20)
    c.drawString(M, H - 14 * mm, "5.2 Building from 10%, 5% and 1%")
    c.setFillColor(MUTED)
    c.setFont("Book", 11)
    c.drawString(M, H - 21 * mm, "Benchmark practice: find 10%, 5% and 2% of each number.")
    c.setStrokeColor(TEAL)
    c.setLineWidth(2)
    c.line(M, H - 25 * mm, W - M, H - 25 * mm)

    c.setFillColor(PALE)
    c.roundRect(M, H - 40 * mm, W - 2 * M, 11 * mm, 3 * mm, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Book", 10.5)
    c.drawString(M + 4 * mm, H - 33.5 * mm, "Remember: 5% is half of 10%.  2% is twice 1%.")

    c.setFillColor(MUTED)
    c.setFont("Book", 8)
    c.drawString(M, 5 * mm, "SUNNY'S LEARNING MATH | 5.2 BENCHMARK PERCENTAGES")
    c.drawRightString(W - M, 5 * mm, f"{page} / 10")


def problem_card(c, number, value, x, y, w, h):
    c.setStrokeColor(LINE)
    c.setLineWidth(0.8)
    c.setFillColor(colors.white)
    c.roundRect(x, y - h, w, h, 3 * mm, fill=1, stroke=1)

    c.setFillColor(TEAL)
    c.roundRect(x, y - 9 * mm, w, 9 * mm, 3 * mm, fill=1, stroke=0)
    c.rect(x, y - 9 * mm, w, 4 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("BookBold", 11)
    c.drawString(x + 4 * mm, y - 6 * mm, f"QUESTION {number}")

    c.setFillColor(INK)
    c.setFont("BookBold", 14)
    c.drawString(x + 4 * mm, y - 16 * mm, f"Find each percentage of {value}.")

    labels = ("10%", "5%", "2%")
    row_y = y - 25 * mm
    for i, label in enumerate(labels):
        yy = row_y - i * 9 * mm
        c.setFont("BookBold", 13)
        c.drawString(x + 6 * mm, yy, f"{label} of {value}")
        c.setFont("Book", 13)
        c.drawString(x + 42 * mm, yy, "=")
        c.setStrokeColor(colors.HexColor("#91A9A6"))
        c.setLineWidth(0.7)
        c.line(x + 49 * mm, yy - 1.2 * mm, x + w - 6 * mm, yy - 1.2 * mm)


def main():
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle("Sunny's Learning Math 5.2 Benchmark Percentages - 100 Problems")
    c.setAuthor("Sunny's Learning Math")

    gap_x = 5 * mm
    gap_y = 4 * mm
    card_w = (W - 2 * M - gap_x) / 2
    top = H - 44 * mm
    bottom = 11 * mm
    card_h = (top - bottom - 4 * gap_y) / 5

    for page in range(1, 11):
        header(c, page)
        for local in range(10):
            idx = (page - 1) * 10 + local
            col = local % 2
            row = local // 2
            x = M + col * (card_w + gap_x)
            y = top - row * (card_h + gap_y)
            problem_card(c, idx + 1, VALUES[idx], x, y, card_w, card_h)
        c.showPage()

    c.save()
    print(OUT)


if __name__ == "__main__":
    main()
