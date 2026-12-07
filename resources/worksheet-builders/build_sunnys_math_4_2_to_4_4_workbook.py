from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether

HERE = Path(__file__).resolve().parent
OUT = HERE / "Sunnys_Learning_Math_4.2_to_4.4_30Q_Workbook.pdf"

pdfmetrics.registerFont(TTFont("Book", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("BookBold", r"C:\Windows\Fonts\arialbd.ttf"))

NAVY = colors.HexColor("#10233F")
TEAL = colors.HexColor("#168F83")
INK = colors.HexColor("#142033")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#B8C9C7")
PW, PH = A4
MARGIN = 5 * mm
GAP = 4 * mm
COL = (PW - 2 * MARGIN - GAP) / 2

S = {
    "title": ParagraphStyle("title", fontName="BookBold", fontSize=23, leading=27, textColor=NAVY, spaceAfter=4*mm),
    "subtitle": ParagraphStyle("subtitle", fontName="BookBold", fontSize=16, leading=20, textColor=NAVY, spaceAfter=4*mm),
    "section": ParagraphStyle("section", fontName="BookBold", fontSize=18, leading=22, textColor=NAVY, spaceAfter=3*mm),
    "head": ParagraphStyle("head", fontName="BookBold", fontSize=12, leading=15, textColor=colors.white),
    "prompt": ParagraphStyle("prompt", fontName="Book", fontSize=14, leading=18, textColor=INK),
    "equation": ParagraphStyle("equation", fontName="Book", fontSize=17, leading=22, textColor=INK, leftIndent=4*mm, spaceBefore=2*mm),
}

chapters = [
    ("4.2 One-Step Equations", "Use one inverse operation. Show the same operation on both sides.", [
        ("Solve for x.", "x + 17 = 42"),
        ("Solve for y.", "y − 23 = −8"),
        ("Solve for a.", "−14 + a = 9"),
        ("Solve for m.", "7m = 63"),
        ("Solve for p.", "−6p = 54"),
        ("Solve for q.", "q ÷ 8 = −5"),
        ("Solve for t.", "t ÷ (−7) = 6"),
        ("Solve for n.", "3.5 + n = 11.2"),
        ("Solve for r.", "0.4r = 3.6"),
        ("A number decreased by 18 is 27. Form an equation and find the number.", ""),
    ]),
    ("4.3 Two-Step Equations", "Undo addition or subtraction first, then undo multiplication or division.", [
        ("Solve for x.", "3x + 8 = 29"),
        ("Solve for y.", "5y − 12 = 33"),
        ("Solve for a.", "−4a + 7 = 31"),
        ("Solve for m.", "6 − 3m = 24"),
        ("Solve for p.", "p ÷ 5 + 9 = 15"),
        ("Solve for q.", "q ÷ 4 − 7 = −2"),
        ("Solve for t.", "0.6t + 1.8 = 6"),
        ("Solve for n.", "2.5n − 4.75 = 10.25"),
        ("Seven more than twice a number is 39. Form an equation and find the number.", ""),
        ("A cinema charges a $4 booking fee plus $9 per ticket. The total is $58. Find the number of tickets.", ""),
    ]),
    ("4.4 Multi-Term Equations", "Expand or collect terms first. Keep the equation balanced at every step.", [
        ("Solve for x.", "7x − 5 = 3x + 27"),
        ("Solve for y.", "9y + 14 = 5y − 10"),
        ("Solve for a.", "4(a + 3) = 36"),
        ("Solve for m.", "3(2m − 5) = 27"),
        ("Solve for p.", "5(p − 2) = 3p + 18"),
        ("Solve for q.", "2(3q + 4) = 5q − 7"),
        ("Solve for t.", "4t − 3(t + 5) = 9"),
        ("Solve for n.", "6 − 2(3n − 4) = 26"),
        ("The perimeter of a rectangle is 46 cm. Its length is x + 5 cm and its width is x − 2 cm. Form an equation and find both dimensions.", ""),
        ("Three consecutive integers have a sum of 72. Form an equation and find the integers.", ""),
    ]),
]

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(MUTED)
    canvas.setFont("Book", 8)
    canvas.drawString(MARGIN, 2.2*mm, "SUNNY'S LEARNING MATH | EQUATIONS 4.2-4.4")
    canvas.drawRightString(PW-MARGIN, 2.2*mm, str(doc.page))
    canvas.restoreState()

class TwoColumnDoc(BaseDocTemplate):
    def __init__(self, path):
        super().__init__(str(path), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                         topMargin=7*mm, bottomMargin=7*mm,
                         title="Sunny's Learning Math 4.2 to 4.4 Workbook",
                         author="Sunny's Learning Math")
        frames = [
            Frame(MARGIN, 7*mm, COL, PH-14*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
            Frame(MARGIN+COL+GAP, 7*mm, COL, PH-14*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
        ]
        self.addPageTemplates(PageTemplate("two", frames=frames, onPage=footer))

def question_box(num, prompt, equation):
    content = [Paragraph(prompt, S["prompt"])]
    if equation:
        content.append(Paragraph(equation, S["equation"]))
    table = Table([
        [Paragraph(f"QUESTION {num}", S["head"])],
        [content],
        [[Spacer(1, 41*mm)]],
    ], colWidths=[COL], splitByRow=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), TEAL),
        ("BOX", (0,0), (-1,1), .55, TEAL),
        ("LEFTPADDING", (0,0), (-1,1), 9), ("RIGHTPADDING", (0,0), (-1,1), 9),
        ("TOPPADDING", (0,0), (-1,1), 7), ("BOTTOMPADDING", (0,0), (-1,1), 7),
        ("VALIGN", (0,0), (-1,1), "TOP"),
        ("BOX", (0,2), (-1,2), 0, colors.white),
        ("LEFTPADDING", (0,2), (-1,2), 0), ("RIGHTPADDING", (0,2), (-1,2), 0),
        ("TOPPADDING", (0,2), (-1,2), 0), ("BOTTOMPADDING", (0,2), (-1,2), 0),
    ]))
    return KeepTogether([table, Spacer(1, 3*mm)])

story = [
    Paragraph("SUNNY'S LEARNING MATH", S["title"]),
    Paragraph("Equations Practice Workbook | Chapters 4.2-4.4", S["subtitle"]),
]
qn = 1
for ci, (title, instruction, questions) in enumerate(chapters):
    if ci:
        story.append(PageBreak())
    story.extend([Paragraph(title, S["section"]), Paragraph(instruction, S["prompt"]), Spacer(1, 3*mm)])
    for prompt, equation in questions:
        story.append(question_box(qn, prompt, equation))
        qn += 1

TwoColumnDoc(OUT).build(story)
print(OUT)
