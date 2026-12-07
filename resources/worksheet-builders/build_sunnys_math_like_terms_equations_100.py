from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


OUT = Path(__file__).resolve().parent / "Sunnys_Learning_Math_Like_Term_Equations_100_Problems.pdf"
W, H = A4
M = 10 * mm
NAVY = colors.HexColor("#10233F")
TEAL = colors.HexColor("#168F83")
INK = colors.HexColor("#142033")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#BFD0CE")

pdfmetrics.registerFont(TTFont("Book", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("BookBold", r"C:\Windows\Fonts\arialbd.ttf"))


def build_no_parentheses():
    """Create ax +/- bx = c equations with integer solutions."""
    equations, answers = [], []
    for i in range(50):
        solution = (i % 13) + 2
        if 25 <= i < 35 or i >= 45:
            solution *= -1
        a = 2 + (i * 3) % 11
        if i % 2 == 0:
            b = 2 + (i * 5) % 9
            combined = a + b
            equation = f"{a}x + {b}x = {combined * solution}"
        else:
            b = 1 + (i * 4) % max(2, a)
            if b >= a:
                b = a - 1
            combined = a - b
            equation = f"{a}x - {b}x = {combined * solution}"
        equations.append(equation)
        answers.append(solution)
    assert len(set(equations)) == 50
    return equations, answers


def build_parentheses():
    """Create k(ax +/- bx) = c equations that require distribution."""
    equations, answers = [], []
    for i in range(50):
        solution = (i % 11) + 2
        if 20 <= i < 30 or i >= 45:
            solution *= -1
        outer = 2 + (i * 2) % 7
        a = 2 + (i * 3) % 10
        if i % 2 == 0:
            b = 1 + (i * 5) % 8
            combined = a + b
            inside = f"{a}x + {b}x"
        else:
            b = 1 + (i * 4) % max(2, a)
            if b >= a:
                b = a - 1
            combined = a - b
            inside = f"{a}x - {b}x"
        rhs = outer * combined * solution
        equations.append(f"{outer}({inside}) = {rhs}")
        answers.append(solution)
    assert len(set(equations)) == 50
    return equations, answers


PLAIN_EQS, PLAIN_ANS = build_no_parentheses()
PAREN_EQS, PAREN_ANS = build_parentheses()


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
    c.drawString(M, 5 * mm, "SUNNY'S LEARNING MATH | LIKE-TERM EQUATIONS")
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
    c.setFont("BookBold", 17)
    c.drawString(x + 5 * mm, y - 19 * mm, equation)
    c.setStrokeColor(colors.HexColor("#8CA5A2"))
    c.setLineWidth(0.7)
    for i in range(2):
        yy = y - 29 * mm - i * 10 * mm
        c.line(x + 5 * mm, yy, x + w - 5 * mm, yy)


def main():
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle("Sunny's Learning Math - Like-Term Equations - 100 Problems")
    c.setAuthor("Sunny's Learning Math")
    gap_x, gap_y = 5 * mm, 5 * mm
    top, bottom = H - 31 * mm, 12 * mm
    card_w = (W - 2 * M - gap_x) / 2
    card_h = (top - bottom - 4 * gap_y) / 5
    sections = [
        ("Like-Term Equations without Parentheses",
         "Combine the x-terms first, then solve the equation.", PLAIN_EQS),
        ("Like-Term Equations with Parentheses",
         "Distribute the outside coefficient, combine the x-terms, then solve.", PAREN_EQS),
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
