from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether

HERE = Path(__file__).resolve().parent
WORKBOOK = HERE / "Sunnys_Learning_Math_1.2_1.3_Extra_30Q_Workbook.pdf"
SOLUTIONS = HERE / "Sunnys_Learning_Math_1.2_1.3_Extra_30Q_Solutions.pdf"
ADV_WORKBOOK = HERE / "Sunnys_Learning_Math_1.2_1.3_Advanced_20Q_Workbook.pdf"
ADV_SOLUTIONS = HERE / "Sunnys_Learning_Math_1.2_1.3_Advanced_20Q_Solutions.pdf"

pdfmetrics.registerFont(TTFont("Book", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("BookBold", r"C:\Windows\Fonts\arialbd.ttf"))

NAVY = colors.HexColor("#10233F")
TEAL = colors.HexColor("#168F83")
INK = colors.HexColor("#142033")
MUTED = colors.HexColor("#64748B")
PALE = colors.HexColor("#F3F8F7")
LINE = colors.HexColor("#B8C9C7")
WHITE = colors.white
PW, PH = A4
MARGIN = 5 * mm
GAP = 4 * mm
COL = (PW - 2 * MARGIN - GAP) / 2

styles = {
    "title": ParagraphStyle("title", fontName="BookBold", fontSize=24, leading=28, textColor=NAVY, spaceAfter=5*mm),
    "section": ParagraphStyle("section", fontName="BookBold", fontSize=18, leading=22, textColor=NAVY, spaceBefore=2*mm, spaceAfter=3*mm),
    "head": ParagraphStyle("head", fontName="BookBold", fontSize=12, leading=15, textColor=WHITE),
    "q": ParagraphStyle("q", fontName="Book", fontSize=14, leading=18, textColor=INK),
    "formula": ParagraphStyle("formula", fontName="Book", fontSize=16, leading=21, textColor=INK, leftIndent=4*mm, spaceBefore=2*mm),
    "answer": ParagraphStyle("answer", fontName="Book", fontSize=14, leading=19, textColor=INK),
    "small": ParagraphStyle("small", fontName="Book", fontSize=9, leading=11, textColor=MUTED),
}

sections = [
    ("1.2 Directed Numbers", [
        ("Calculate.", "−18 + 27 − 14", "−18 + 27 = 9, and 9 − 14 = −5.  Answer: −5"),
        ("Calculate.", "35 − (−17) − 26", "Subtracting −17 is adding 17: 35 + 17 − 26 = 52 − 26 = 26."),
        ("Evaluate.", "(−8) × 7 + 19", "(−8) × 7 = −56, so −56 + 19 = −37."),
        ("Evaluate.", "(−9) × (−6) ÷ 3", "(−9) × (−6) = 54, and 54 ÷ 3 = 18."),
        ("Calculate.", "−48 ÷ 6 − (−5)", "−48 ÷ 6 = −8. Then −8 − (−5) = −8 + 5 = −3."),
        ("The temperature is −4°C. It falls by 9°C, then rises by 6°C. Find the final temperature.", "", "−4 − 9 + 6 = −13 + 6 = −7.  Answer: −7°C"),
        ("A submarine is at −32 m relative to sea level. It rises 15 m and then descends 11 m. Find its final position.", "", "−32 + 15 − 11 = −17 − 11 = −28.  Answer: −28 m"),
        ("Insert <, > or =.", "−13  □  −8", "−13 is farther left on the number line, so −13 < −8."),
        ("Arrange the numbers from least to greatest.", "5,  −2,  −11,  0,  7,  −5", "−11, −5, −2, 0, 5, 7"),
        ("A lift starts on floor −2, goes up 11 floors, down 15 floors, and up 4 floors. Where does it finish?", "", "−2 + 11 − 15 + 4 = 9 − 15 + 4 = −6 + 4 = −2. It finishes on floor −2."),
        ("Evaluate, following the order of operations.", "−6 − 3 × [4 − (−2)]", "Evaluate the bracket first: 4 − (−2) = 6. Then 3 × 6 = 18, so −6 − 18 = −24."),
        ("Find the integer n.", "−4n + 7 = 31", "Subtract 7: −4n = 24. Divide by −4: n = −6."),
        ("The product of three consecutive integers is negative. The middle integer is −3. Find the product.", "", "The integers are −4, −3 and −2. Their product is (−4)(−3)(−2) = 12(−2) = −24."),
        ("A diver is at −18 m. She rises 7 m, descends twice that distance, and then rises 5 m. Find her final position.", "", "−18 + 7 − 2(7) + 5 = −18 + 7 − 14 + 5 = −20. Answer: −20 m"),
        ("A student claims that −5 − (−8) = −13. Identify the error and give the correct answer.", "", "Subtracting a negative is equivalent to adding its positive. Therefore −5 − (−8) = −5 + 8 = 3, not −13."),
    ]),
    ("1.3 Decimal Operations", [
        ("Calculate.", "18.407 + 6.95", "Align decimal points: 18.407 + 6.950 = 25.357."),
        ("Calculate.", "40 − 17.638", "Write 40 as 40.000: 40.000 − 17.638 = 22.362."),
        ("Calculate.", "3.75 × 0.48", "375 × 48 = 18,000. There are four decimal places, so the answer is 1.8000 = 1.8."),
        ("Calculate.", "0.064 × 2.5", "64 × 25 = 1,600. There are four decimal places, so the answer is 0.1600 = 0.16."),
        ("Calculate.", "8.64 ÷ 0.12", "Multiply both numbers by 100: 864 ÷ 12 = 72."),
        ("Calculate.", "5.775 ÷ 0.7", "Multiply both numbers by 10: 57.75 ÷ 7 = 8.25."),
        ("A notebook costs $3.85. Find the cost of 7 notebooks.", "", "3.85 × 7 = 26.95.  Answer: $26.95"),
        ("A 12.6 m rope is cut into 8 equal pieces. Find the length of each piece.", "", "12.6 ÷ 8 = 1.575.  Answer: 1.575 m"),
        ("A tank contains 24.75 L. Then 8.6 L is used and 3.425 L is added. How much water is in the tank now?", "", "24.75 − 8.6 + 3.425 = 16.15 + 3.425 = 19.575.  Answer: 19.575 L"),
        ("Evaluate, following the order of operations.", "6.4 + 3.2 × 1.75", "Multiply first: 3.2 × 1.75 = 5.6. Then 6.4 + 5.6 = 12."),
        ("Evaluate, following the order of operations.", "18.6 − 2.4 × 3.75", "Multiply first: 2.4 × 3.75 = 9. Then 18.6 − 9 = 9.6."),
        ("Find the missing number.", "□ × 0.48 = 7.92", "Divide both sides by 0.48: □ = 7.92 ÷ 0.48 = 16.5."),
        ("A shop reduces a $48.75 item by $6.80, then adds a delivery charge of $4.95. Find the final cost.", "", "48.75 − 6.80 + 4.95 = 41.95 + 4.95 = 46.90. Answer: $46.90"),
        ("A runner completes 3 laps of 0.875 km and then runs another 1.46 km. Find the total distance.", "", "3 × 0.875 + 1.46 = 2.625 + 1.46 = 4.085. Answer: 4.085 km"),
        ("A student calculates 4.2 ÷ 0.06 as 0.7. Explain the place-value error and give the correct answer.", "", "Multiply both numbers by 100, not by different scale factors: 4.2 ÷ 0.06 = 420 ÷ 6 = 70. The decimal point in 0.7 is incorrect."),
    ]),
]

advanced_sections = [
    ("1.2 Directed Numbers - Advanced", sections[0][1][-5:] + [
        ("Find the value of the expression when a = −4 and b = 7.", "2a − 3b − (a + b)", "Substitute a = −4 and b = 7: 2(−4) − 3(7) − (−4 + 7) = −8 − 21 − 3 = −32."),
        ("Two integers have a sum of −7 and a product of 12. Find the integers.", "", "Factor pairs of 12 with a negative sum must both be negative. Since (−3) + (−4) = −7 and (−3)(−4) = 12, the integers are −3 and −4."),
        ("Starting at −5 on a number line, a point moves right 3 units and left 7 units. This two-move pattern is repeated four times. Find the final position.", "", "Each pattern changes the position by 3 − 7 = −4. Four patterns change it by 4(−4) = −16. Final position: −5 − 16 = −21."),
        ("Find all integers x satisfying both conditions.", "−6 < x ≤ 3  and  |x| > 1", "The integers from −5 to 3 are considered. Excluding −1, 0 and 1 gives x = −5, −4, −3, −2, 2, 3."),
        ("A game awards 8 points for a win and deducts 5 points for a loss. A player has 6 wins and finishes with 23 points. How many losses did the player have?", "", "Six wins give 6 × 8 = 48 points. If l is the number of losses, 48 − 5l = 23. Thus 5l = 25 and l = 5 losses."),
    ]),
    ("1.3 Decimal Operations - Advanced", sections[1][1][-5:] + [
        ("Evaluate. Give the exact decimal answer.", "(7.25 − 3.875) ÷ 0.45", "7.25 − 3.875 = 3.375. Then 3.375 ÷ 0.45 = 337.5 ÷ 45 = 7.5."),
        ("A rectangular floor is 4.8 m long and 3.75 m wide. Tiles cover 0.09 m² each. How many tiles are needed if there is no waste?", "", "Floor area = 4.8 × 3.75 = 18 m². Number of tiles = 18 ÷ 0.09 = 200."),
        ("A 15.6 L container is 0.35 full. Then 4.275 L is added. How much more is needed to fill it?", "", "Initial amount = 15.6 × 0.35 = 5.46 L. After adding: 5.46 + 4.275 = 9.735 L. Needed: 15.6 − 9.735 = 5.865 L."),
        ("A number is multiplied by 1.25 and then 2.4 is subtracted. The result is 8.85. Find the number.", "", "Let the number be x. Then 1.25x − 2.4 = 8.85, so 1.25x = 11.25 and x = 11.25 ÷ 1.25 = 9."),
        ("A student rounds 6.48 to 6.5 and 2.91 to 2.9, then estimates their product. Calculate the estimate and the exact product, and find the difference.", "", "Estimate: 6.5 × 2.9 = 18.85. Exact product: 6.48 × 2.91 = 18.8568. Difference: 18.8568 − 18.85 = 0.0068."),
    ]),
]

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Book", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(MARGIN, 2.2*mm, "SUNNY'S LEARNING MATH | EXTRA PRACTICE 1.2 & 1.3")
    canvas.drawRightString(PW-MARGIN, 2.2*mm, str(doc.page))
    canvas.restoreState()

class TwoColumnDoc(BaseDocTemplate):
    def __init__(self, path, title):
        super().__init__(str(path), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                         topMargin=7*mm, bottomMargin=7*mm, title=title,
                         author="Sunny's Learning Math")
        frames = [
            Frame(MARGIN, 7*mm, COL, PH-14*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
            Frame(MARGIN+COL+GAP, 7*mm, COL, PH-14*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
        ]
        self.addPageTemplates(PageTemplate("two", frames=frames, onPage=footer))

def question_box(num, prompt, formula, solution=None):
    content = [Paragraph(prompt, styles["q"])]
    if formula:
        content += [Paragraph(formula, styles["formula"])]
    rows = [[Paragraph(f"QUESTION {num}", styles["head"])], [content]]
    if solution is None:
        rows.append([[Spacer(1, 39*mm)]])
    else:
        rows.append([Paragraph("ANSWER AND REASONING", styles["head"])])
        rows.append([[Paragraph(solution, styles["answer"]), Spacer(1, 7*mm)]])
    table = Table(rows, colWidths=[COL], splitByRow=1)
    commands = [
        ("BACKGROUND", (0,0), (-1,0), TEAL),
        ("BOX", (0,0), (-1,-1), .55, LINE),
        ("LEFTPADDING", (0,0), (-1,-1), 9), ("RIGHTPADDING", (0,0), (-1,-1), 9),
        ("TOPPADDING", (0,0), (-1,-1), 7), ("BOTTOMPADDING", (0,0), (-1,-1), 7),
    ]
    if solution is None:
        commands += [("BOX", (0,2), (-1,2), 0, WHITE), ("BACKGROUND", (0,2), (-1,2), WHITE)]
    else:
        commands += [("BACKGROUND", (0,2), (-1,2), NAVY), ("BOX", (0,3), (-1,3), 0, WHITE)]
    table.setStyle(TableStyle(commands))
    return KeepTogether([table, Spacer(1, 3*mm)])

def build(path, solutions=False, dataset=None, subtitle=None):
    dataset = sections if dataset is None else dataset
    story = [Paragraph("SUNNY'S LEARNING MATH", styles["title"]),
             Paragraph((subtitle or "Extra Practice: 1.2 Directed Numbers & 1.3 Decimal Operations") + (" | Solutions" if solutions else " | Workbook"), styles["section"]),
             Spacer(1, 2*mm)]
    qn = 1
    for si, (title, questions) in enumerate(dataset):
        if si:
            story.append(PageBreak())
        story.append(Paragraph(title, styles["section"]))
        for prompt, formula, answer in questions:
            story.append(question_box(qn, prompt, formula, answer if solutions else None))
            qn += 1
    TwoColumnDoc(path, path.stem).build(story)

build(WORKBOOK, False)
build(SOLUTIONS, True)
build(ADV_WORKBOOK, False, advanced_sections, "Advanced Practice: 1.2 Directed Numbers & 1.3 Decimal Operations")
build(ADV_SOLUTIONS, True, advanced_sections, "Advanced Practice: 1.2 Directed Numbers & 1.3 Decimal Operations")
print(WORKBOOK)
print(SOLUTIONS)
print(ADV_WORKBOOK)
print(ADV_SOLUTIONS)
