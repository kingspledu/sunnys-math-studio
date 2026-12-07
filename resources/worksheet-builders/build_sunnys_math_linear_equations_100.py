from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


OUT = Path(__file__).resolve().parent / "Sunnys_Learning_Math_Linear_Equations_100_Problems.pdf"
W, H = A4
M = 10 * mm
NAVY = colors.HexColor("#10233F")
TEAL = colors.HexColor("#168F83")
INK = colors.HexColor("#142033")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#BFD0CE")

pdfmetrics.registerFont(TTFont("Book", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("BookBold", r"C:\Windows\Fonts\arialbd.ttf"))


def make_unit_coefficient():
    # x + a = b / x - a = b.  The coefficient of x is always 1.
    solutions = [
        4, 7, 9, 12, 15, 18, 21, 24, 27, 30,
        5, 8, 11, 14, 17, 20, 23, 26, 29, 32,
        -3, -6, -9, -12, -15, -18, -21, -24, -27, -30,
        -4, -7, -10, -13, -16, -19, -22, -25, -28, -31,
        6, 13, 19, 25, 31, -8, -14, -20, -26, -32,
    ]
    constants = [
        3, 5, 8, 11, 14, 17, 20, 23, 26, 29,
        7, 10, 13, 16, 19, 22, 25, 28, 31, 34,
        4, 7, 10, 13, 16, 19, 22, 25, 28, 31,
        6, 9, 12, 15, 18, 21, 24, 27, 30, 33,
        35, 18, 27, 39, 46, 12, 17, 23, 31, 38,
    ]
    equations = []
    answers = []
    for i, (sol, a) in enumerate(zip(solutions, constants)):
        if i % 2 == 0:
            b = sol + a
            equations.append(f"x + {a} = {b}")
        else:
            b = sol - a
            equations.append(f"x - {a} = {b}")
        answers.append(sol)
    return equations, answers


def make_coefficient_only():
    # ax = b.  There is no added or subtracted constant term on the left.
    coefficients = [
        2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
        3, 4, 5, 6, 7, 8, 9, 10, 11, 12,
        -2, -3, -4, -5, -6, -7, -8, -9, -10, -11,
        -3, -4, -5, -6, -7, -8, -9, -10, -11, -12,
        13, 14, 15, 16, 18, -13, -14, -15, -16, -18,
    ]
    solutions = [
        4, 5, 6, 7, 8, 9, 10, 11, 12, 13,
        -4, -5, -6, -7, -8, -9, -10, -11, -12, -13,
        5, 6, 7, 8, 9, 10, 11, 12, 13, 14,
        -5, -6, -7, -8, -9, -10, -11, -12, -13, -14,
        6, -7, 8, -9, 10, 6, -7, 8, -9, 10,
    ]
    equations = []
    for a, sol in zip(coefficients, solutions):
        b = a * sol
        if a == -1:
            lhs = "-x"
        elif a < 0:
            lhs = f"-{abs(a)}x"
        else:
            lhs = f"{a}x"
        equations.append(f"{lhs} = {b}")
    return equations, solutions


UNIT_EQS, UNIT_ANS = make_unit_coefficient()
COEFF_EQS, COEFF_ANS = make_coefficient_only()
assert len(UNIT_EQS) == len(set(UNIT_EQS)) == 50
assert len(COEFF_EQS) == len(set(COEFF_EQS)) == 50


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
    c.drawString(M, 5 * mm, "SUNNY'S LEARNING MATH | LINEAR EQUATIONS")
    c.drawRightString(W - M, 5 * mm, f"{page} / 10")


def problem(c, number, equation, x, y, w, h):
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
    c.setFont("BookBold", 18)
    c.drawString(x + 5 * mm, y - 19 * mm, equation)

    c.setStrokeColor(colors.HexColor("#8CA5A2"))
    c.setLineWidth(0.7)
    for i in range(2):
        yy = y - 29 * mm - i * 10 * mm
        c.line(x + 5 * mm, yy, x + w - 5 * mm, yy)


def main():
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle("Sunny's Learning Math - Linear Equations - 100 Problems")
    c.setAuthor("Sunny's Learning Math")
    gap_x, gap_y = 5 * mm, 5 * mm
    top, bottom = H - 31 * mm, 12 * mm
    card_w = (W - 2 * M - gap_x) / 2
    card_h = (top - bottom - 4 * gap_y) / 5
    sections = [
        ("Unit Coefficient Equations", "Solve each equation. The coefficient of x is 1.", UNIT_EQS),
        ("Coefficient-Only Linear Equations", "Solve each equation. There is no constant term beside the x-term.", COEFF_EQS),
    ]
    page = 1
    number = 1
    for title, instruction, equations in sections:
        for chunk in range(5):
            header(c, title, instruction, page)
            for local, equation in enumerate(equations[chunk * 10:(chunk + 1) * 10]):
                col, row = local % 2, local // 2
                px = M + col * (card_w + gap_x)
                py = top - row * (card_h + gap_y)
                problem(c, number, equation, px, py, card_w, card_h)
                number += 1
            c.showPage()
            page += 1
    c.save()
    print(OUT)


if __name__ == "__main__":
    main()
