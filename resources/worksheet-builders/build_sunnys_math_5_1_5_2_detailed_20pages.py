from pathlib import Path
import re, textwrap, subprocess, hashlib
import fitz
from PIL import Image, ImageChops
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUT = Path(__file__).resolve().parent / "Sunnys_Learning_Math_5.1_5.2_Grid_Connected_Bracket_Workbook.pdf"
LATEX_ENGINE = Path.home() / "AppData/Local/Programs/MiKTeX/miktex/bin/x64/pdflatex.exe"
LATEX_CACHE = Path(__file__).resolve().parent / "tmp" / "latex_math"
LATEX_CACHE.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont("Book", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("BookBold", r"C:\Windows\Fonts\arialbd.ttf"))

W,H=A4; M=8*mm; NAVY=colors.HexColor('#10233F'); TEAL=colors.HexColor('#168F83')
INK=colors.HexColor('#142033'); MUTED=colors.HexColor('#64748B'); LINE=colors.HexColor('#B9C9C7')
PALE=colors.HexColor('#F1F8F6'); GOLD=colors.HexColor('#F2B84B')
c=canvas.Canvas(str(OUT),pagesize=A4)
c.setTitle("Sunny's Learning Math 5.1-5.2 Detailed Workbook")
c.setAuthor("Sunny's Learning Math")

def footer(page):
    c.setFillColor(MUTED);c.setFont('Book',8)
    c.drawString(M,4*mm,"SUNNY'S LEARNING MATH | PROPORTION 5.1-5.2")
    c.drawRightString(W-M,4*mm,str(page))

def header(page,title,subtitle=""):
    c.setFillColor(NAVY);c.setFont('BookBold',20);c.drawString(M,H-14*mm,title)
    if subtitle:
        c.setFillColor(MUTED);c.setFont('Book',11);c.drawString(M,H-21*mm,subtitle)
    c.setStrokeColor(TEAL);c.setLineWidth(2);c.line(M,H-25*mm,W-M,H-25*mm)
    footer(page)

def wrapped(text,x,y,width,font='Book',size=13,leading=17,color=INK,max_lines=None):
    c.setFont(font,size);c.setFillColor(color)
    words=text.split(); lines=[]; cur=''
    for word in words:
        test=(cur+' '+word).strip()
        if pdfmetrics.stringWidth(test,font,size)<=width: cur=test
        else:
            if cur: lines.append(cur)
            cur=word
    if cur: lines.append(cur)
    if max_lines: lines=lines[:max_lines]
    for line in lines:
        c.drawString(x,y,line);y-=leading
    return y

def info_box(title,text,x,y,w,h):
    c.setFillColor(PALE);c.roundRect(x,y-h,w,h,4,fill=1,stroke=0)
    c.setFillColor(TEAL);c.rect(x,y-10*mm,w,10*mm,fill=1,stroke=0)
    c.setFillColor(colors.white);c.setFont('BookBold',11);c.drawString(x+4*mm,y-6.7*mm,title)
    wrapped(text,x+4*mm,y-15*mm,w-8*mm,size=12,leading=16)

def latex_math_image(tex_math):
    """Compile real LaTeX math with pdflatex and return a tightly cropped PNG."""
    key = hashlib.sha1(tex_math.encode("utf-8")).hexdigest()[:16]
    png = LATEX_CACHE / f"{key}.png"
    if png.exists(): return png
    job = LATEX_CACHE / key; job.mkdir(exist_ok=True)
    source = job / "formula.tex"
    source.write_text(
        "\\documentclass{article}\n\\pagestyle{empty}\n"
        "\\usepackage{amsmath,amssymb}\n\\begin{document}\n"
        "\\fontsize{28}{32}\\selectfont $\\displaystyle " + tex_math + "$\n"
        "\\end{document}\n", encoding="utf-8")
    subprocess.run([str(LATEX_ENGINE), "-interaction=nonstopmode", "-halt-on-error",
                    "-output-directory", str(job), str(source)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    doc=fitz.open(job / "formula.pdf"); pix=doc[0].get_pixmap(matrix=fitz.Matrix(3,3),alpha=False)
    im=Image.frombytes("RGB",[pix.width,pix.height],pix.samples)
    diff=ImageChops.difference(im,Image.new("RGB",im.size,"white")); bbox=diff.getbbox()
    if not bbox: raise RuntimeError(f"Empty LaTeX render: {tex_math}")
    im.crop((max(0,bbox[0]-6),max(0,bbox[1]-6),min(im.width,bbox[2]+6),min(im.height,bbox[3]+6))).save(png)
    return png

def latex_fraction_image(num, den):
    num=str(num).replace('□',r'\square');den=str(den).replace('□',r'\square')
    return latex_math_image(rf"\frac{{{num}}}{{{den}}}")

def draw_latex(tex,x,y,height,center=False):
    path=latex_math_image(tex)
    with Image.open(path) as im: iw,ih=im.size
    width=height*iw/ih
    if center: x-=width/2
    c.drawImage(ImageReader(str(path)),x,y,width=width,height=height,mask='auto')
    return width

def latex_long_division_image(divisor, dividend):
    """One clean LaTeX array for the complete blank long-division workspace."""
    # Decimal point occupies its own narrow column, so quotient and dividend align.
    blank=r'\underline{\phantom{0}}'
    # Three phantom digits per cell create generous handwriting space without a grid.
    work=r'&\phantom{000}&\phantom{000}&\phantom{000}&\phantom{000}&\phantom{000}&\phantom{000}'
    rows=[]
    for i in range(8):
        rows.append(work + (r'\\[-0.2em]\cline{2-7}' if i in (1,3,5,7) else r'\\[0.95em]'))
    tex=(r'\begin{array}{r@{\,}c@{}c@{}c@{}c@{}c@{}c}'
         +rf'&0&.&{blank}&{blank}&{blank}&{blank}\\[-0.15em]\cline{{2-7}}'
         +rf'{divisor}\mathclose{{\big)}}&{dividend}&.&0&0&0&0\\[0.8em]'
         +''.join(rows)
         +r'&\multicolumn{6}{r}{\phantom{00000}}\end{array}')
    return latex_math_image(tex)

def fraction(x,y,num,den,size=14,color=INK):
    try:
        path=latex_fraction_image(num,den)
        with Image.open(path) as im: iw,ih=im.size
        target_h=size*1.95; target_w=target_h*iw/ih
        c.drawImage(ImageReader(str(path)),x,y-size*.80,width=target_w,height=target_h,mask='auto')
        return target_w
    except Exception:
        pass
    sn=str(num);sd=str(den);small=size*.78
    wn=pdfmetrics.stringWidth(sn,'Book',small);wd=pdfmetrics.stringWidth(sd,'Book',small);fw=max(wn,wd)+6
    c.setFillColor(color);c.setFont('Book',small)
    c.drawString(x+(fw-wn)/2,y+size*.35,sn);c.drawString(x+(fw-wd)/2,y-size*.55,sd)
    c.setStrokeColor(color);c.setLineWidth(.8);c.line(x+1,y+size*.18,x+fw-1,y+size*.18)
    return fw

def draw_rich(s,x,y,size=13):
    # Render the complete expression with real LaTeX. Fall back to token drawing.
    tex=s
    tex=re.sub(r'\[\[([^|]+)\|([^]]+)\]\]',lambda m:rf'\frac{{{m.group(1).replace("□",r"\square")}}}{{{m.group(2).replace("□",r"\square")}}}',tex)
    tex=tex.replace('____',r'\underline{\hspace{1.2cm}}').replace('□',r'\square')
    tex=tex.replace('%',r'\%').replace('×',r'\times ').replace('÷',r'\div ')
    tex=re.sub(r'\bof\b',r'\\text{ of }',tex)
    try:
        path=latex_math_image(tex)
        with Image.open(path) as im: iw,ih=im.size
        target_h=size*2.05;target_w=target_h*iw/ih
        c.drawImage(ImageReader(str(path)),x,y-size*.72,width=target_w,height=target_h,mask='auto')
        return
    except Exception:
        pass
    cur=x
    for part in re.split(r'(\[\[[^]]+\]\])',s):
        if not part: continue
        m=re.fullmatch(r'\[\[([^|]+)\|([^]]+)\]\]',part)
        if m: cur+=fraction(cur,y,m.group(1),m.group(2),size)
        else:
            c.setFont('Book',size);c.setFillColor(INK);c.drawString(cur,y,part);cur+=pdfmetrics.stringWidth(part,'Book',size)

def answer_lines(x,y,w,count=4,spacing=7*mm):
    c.setStrokeColor(colors.HexColor('#D4DFDD'));c.setLineWidth(.45)
    for i in range(count):c.line(x,y-i*spacing,x+w,y-i*spacing)

def card(num,prompt,x,y,w,h,formula=None,lines=3):
    c.setStrokeColor(LINE);c.setFillColor(colors.white);c.roundRect(x,y-h,w,h,3,fill=1,stroke=1)
    c.setFillColor(TEAL);c.roundRect(x,y-9*mm,w,9*mm,3,fill=1,stroke=0);c.rect(x,y-9*mm,w,4*mm,fill=1,stroke=0)
    c.setFillColor(colors.white);c.setFont('BookBold',10.5);c.drawString(x+3*mm,y-6*mm,f"QUESTION {num}")
    yy=wrapped(prompt,x+3*mm,y-14*mm,w-6*mm,size=12.5,leading=16)
    if formula: draw_rich(formula,x+4*mm,yy-3*mm,14); yy-=10*mm
    answer_lines(x+3*mm,y-h+8*mm+(lines-1)*7*mm,w-6*mm,lines)

def long_division(num, divisor, dividend, x,y,w,h):
    c.setStrokeColor(LINE);c.roundRect(x,y-h,w,h,3,fill=0,stroke=1)
    c.setFillColor(TEAL);c.rect(x,y-8*mm,w,8*mm,fill=1,stroke=0)
    c.setFillColor(colors.white);c.setFont('BookBold',10);c.drawString(x+3*mm,y-5.5*mm,f"{num}.  Convert to a decimal")
    # Restore the larger Arial typography used in the original worksheet.
    c.setFillColor(INK);c.setFont('BookBold',14)
    c.drawString(x+4*mm,y-20*mm,f"{dividend} ÷ {divisor} =")

    # Five place-value columns and twelve generous rows for handwritten work.
    cols,rows=5,12;col_w=10*mm;row_h=7*mm
    grid_w=cols*col_w;grid_h=rows*row_h
    gx=x+(w-grid_w)/2;gy=y-27*mm
    c.setStrokeColor(colors.HexColor('#C3D1D0'));c.setLineWidth(.45)
    for i in range(cols+1):
        c.line(gx+i*col_w,gy,gx+i*col_w,gy-grid_h)
    for i in range(rows+1):
        c.line(gx,gy-i*row_h,gx+grid_w,gy-i*row_h)

    labels=('1s','0.1','0.01','0.001','0.0001')
    c.setFillColor(MUTED);c.setFont('Book',7.5)
    for i,label in enumerate(labels):
        c.drawCentredString(gx+(i+.5)*col_w,gy+2.3*mm,label)

    # Quotient row. The decimal point lies precisely on the first boundary.
    bar_y=gy-row_h
    c.setFillColor(INK);c.setFont('BookBold',15)
    c.drawCentredString(gx+.5*col_w,bar_y+1.8*mm,'0')
    c.drawCentredString(gx+col_w,bar_y+1.8*mm,'.')

    # The curved bracket ends at the exact point where the top bar begins.
    # This eliminates the gap/overlap visible in the earlier version.
    c.setStrokeColor(NAVY);c.setLineWidth(1.35)
    bracket=c.beginPath()
    bracket.moveTo(gx-5.5*mm,bar_y-8.5*mm)
    bracket.curveTo(gx-2.6*mm,bar_y-8.5*mm,
                    gx-1.5*mm,bar_y-2.0*mm,
                    gx,bar_y)
    c.drawPath(bracket,stroke=1,fill=0)
    c.line(gx,bar_y,gx+grid_w,bar_y)

    # Divisor and dividend use the same restored Arial font and size.
    dividend_y=gy-2*row_h+1.8*mm
    c.setFillColor(INK);c.setFont('BookBold',15)
    c.drawRightString(gx-6.0*mm,dividend_y,str(divisor))
    c.drawCentredString(gx+.5*col_w,dividend_y,str(dividend))
    c.drawCentredString(gx+col_w,dividend_y,'.')
    for i in range(1,5):
        c.drawCentredString(gx+(i+.5)*col_w,dividend_y,'0')

division=[(16,7),(8,5),(16,11),(25,9),(40,13),(32,15),(20,7),(16,13),(8,3),(25,17),(40,29),(50,23),(80,37),(125,41),(16,15),(20,13),(25,19),(40,31),(50,47),(125,87)]

# Pages 1-10: 20 vertical long-division problems with a large working grid.
for p in range(1,11):
    header(p,"Decimal Long Division","Write the quotient above the bracket. Keep every decimal point in the same vertical column.")
    y=H-31*mm
    for j in range(2):
        d,n=division[(p-1)*2+j];long_division((p-1)*2+j+1,d,n,M,y,W-2*M,112*mm);y-=119*mm
    c.showPage()

pages=[
("5.1A Fractions, Decimals and Percentages","One proportion can be written in three equivalent forms.","Divide numerator by denominator for a decimal. Multiply the decimal by 100 for a percentage.",[
("Complete the equivalence.","[[3|4]] = ____ = ____%"),("Complete the equivalence.","[[7|20]] = ____ = ____%"),("Complete the equivalence.","[[9|25]] = ____ = ____%"),("Complete the equivalence.","[[11|40]] = ____ = ____%"),("Complete the equivalence.","[[13|50]] = ____ = ____%"),("Complete the equivalence.","[[17|80]] = ____ = ____%")]),
("5.1B Fractions to Decimals","Use division. Add zeros after the decimal point when needed.","A terminating decimal ends. A recurring decimal repeats forever; show repetition with dots or a bar.",[
("Convert to a decimal.","[[5|8]]"),("Convert to a decimal.","[[13|20]]"),("Convert to a decimal.","[[17|25]]"),("Convert to a decimal.","[[19|40]]"),("Convert to a decimal.","[[7|16]]"),("State whether it terminates or recurs.","[[5|12]]")]),
("5.1C Decimals to Fractions","Use place value, then simplify with the highest common factor.","Example: 0.36 = 36/100 = 9/25. The number of decimal places determines the power of 10.",[
("Write as a fraction in simplest form.","0.45"),("Write as a fraction in simplest form.","0.125"),("Write as a fraction in simplest form.","0.72"),("Write as a fraction in simplest form.","0.375"),("Write as a fraction in simplest form.","1.35"),("Explain each simplification step.","0.0625")]),
("5.1D Decimals and Percentages","Percent means ‘per hundred’.","Decimal to percent: multiply by 100. Percent to decimal: divide by 100. Track the decimal point, not just the digits.",[
("Convert to a percentage.","0.47"),("Convert to a percentage.","0.085"),("Convert to a percentage.","1.26"),("Convert to a decimal.","62%"),("Convert to a decimal.","7.5%"),("Convert to a decimal.","135%")]),
("5.1E Percentages to Fractions","Write the percentage over 100, then simplify.","Percentages greater than 100% give fractions greater than 1. Decimal percentages can first be multiplied to clear decimals.",[
("Convert to a fraction in simplest form.","35%"),("Convert to a fraction in simplest form.","12.5%"),("Convert to a fraction in simplest form.","72%"),("Convert to a fraction in simplest form.","140%"),("Convert to a fraction in simplest form.","2.5%"),("Convert to a mixed number.","225%")]),
("5.1F Mixed Conversion Practice","Choose the most efficient route between forms.","For familiar fractions, use known equivalents. Otherwise divide carefully and check whether the result is reasonable.",[
("Fill both blanks.","[[3|5]] = ____ = ____%"),("Fill both blanks.","0.875 = [[____|____]] = ____%"),("Fill both blanks.","45% = ____ = [[____|____]]"),("Fill both blanks.","[[7|8]] = ____ = ____%"),("Fill both blanks.","1.2 = [[____|____]] = ____%"),("Fill both blanks.","6.25% = ____ = [[____|____]]")]),
("5.1G Comparing Proportions","Convert all values to one common form before comparing.","Decimals are often quickest. Preserve exact values long enough to avoid rounding errors.",[
("Insert <, > or =.","[[3|5]]  □  58%"),("Insert <, > or =.","0.72  □  [[18|25]]"),("Insert <, > or =.","12.5%  □  [[1|8]]"),("Order least to greatest.","0.48,  [[1|2]],  47%"),("Order greatest to least.","[[7|10]],  0.68,  72%"),("Which is closest to 60%? Explain.","[[5|8]],  0.58,  [[11|20]]")]),
("5.1H Recurring Decimals and Reasoning","Recognise fractions whose denominators do not reduce to powers of 2 and 5.","After simplifying, denominators containing other prime factors produce recurring decimals.",[
("Calculate and identify the repeating pattern.","[[1|3]]"),("Calculate and identify the repeating pattern.","[[2|11]]"),("Does the decimal terminate or recur? Explain.","[[7|30]]"),("Does the decimal terminate or recur? Explain.","[[9|40]]"),("Write 0.333... as a fraction.",""),("A student says 2/15 terminates because 15 contains 5. Correct the reasoning.","")]),
("5.1I Conversion Problems","Use equivalent forms to interpret real quantities.","Always attach the correct unit and decide whether a percentage can reasonably exceed 100%.",[
("18 of 24 students submitted work. Express this as a fraction, decimal and percentage.",""),("A 0.625 L bottle is full. Express 0.625 as a simplified fraction.",""),("A battery is at 7/20 capacity. Express this as a percentage.",""),("A price becomes 1.15 times its original value. Express the multiplier as a percentage.",""),("A survey reports 0.042 of responses. Express this as a percentage.",""),("Create three equivalent representations of 82.5%.","")]),
("5.1 Review","Mixed retrieval practice: convert, compare and justify.","Show one complete method for every answer. Estimate first when a decimal has several places.",[
("Convert to decimal and percentage.","[[23|40]]"),("Convert to a simplified fraction.","0.84"),("Convert to decimal and fraction.","162.5%"),("Order least to greatest.","[[5|8]],  61%,  0.605"),("Find the missing numerator.","[[□|80]] = 37.5%"),("Explain why 0.24999... is equal to 0.25.","")]),
("5.2A Percentage of an Amount","A percentage of an amount is a multiplication.","Convert the percentage to a decimal or fraction, then multiply by the amount. Check the result against 0%, 50% and 100%.",[
("Find the amount.","25% of 84"),("Find the amount.","50% of 136"),("Find the amount.","10% of 470"),("Find the amount.","75% of 92"),("Find the amount.","20% of 165"),("Find the amount.","5% of 360")]),
("5.2B Building from 10%, 5% and 1%","Break awkward percentages into easy benchmark percentages.","Example: 17% = 10% + 5% + 2%. Record each partial amount before adding.",[
("Find using benchmark percentages.","17% of 240"),("Find using benchmark percentages.","23% of 350"),("Find using benchmark percentages.","14% of 625"),("Find using benchmark percentages.","32% of 480"),("Find using benchmark percentages.","7% of 760"),("Find using benchmark percentages.","19% of 540")]),
("5.2C Fraction and Multiplier Methods","Select a fraction method for familiar percentages and a decimal multiplier for others.","Useful facts: 12.5% = 1/8, 25% = 1/4, 37.5% = 3/8, 62.5% = 5/8.",[
("Find efficiently.","12.5% of 640"),("Find efficiently.","37.5% of 320"),("Find efficiently.","62.5% of 144"),("Use a decimal multiplier.","18% of 735"),("Use a decimal multiplier.","42% of 265"),("Compare two methods for this calculation.","35% of 480")]),
("5.2D Finding the Percentage","Use part ÷ whole × 100%.","The denominator must be the whole or original amount. Label the part and whole before calculating.",[
("What percentage of 80 is 28?",""),("18 is what percentage of 72?",""),("45 is what percentage of 120?",""),("A student scores 34 out of 40. Find the percentage.",""),("21 of 60 books are fiction. Find the percentage.",""),("A tank contains 42 L out of 56 L. Find the percentage full.","")]),
("5.2E Multi-Step Applications","Read carefully: some questions require the remainder after finding a percentage.","Write an equation before calculating. Keep money answers to the nearest cent when needed.",[
("A $240 coat is discounted by 15%. Find the discount and sale price.",""),("A class of 32 has 62.5% present. How many are absent?",""),("A 750 g mixture contains 28% nuts. Find the mass that is not nuts.",""),("A $68 bill has a 12.5% service charge. Find the total.",""),("A 1,200-seat hall is 85% full. How many seats are empty?",""),("A runner completes 72% of 25 km. How far remains?","")]),
]

def lesson_page(page,title,subtitle,concept,items,start_num):
    header(page,title,subtitle);info_box("KEY IDEA",concept,M,H-30*mm,W-2*M,34*mm)
    cols=2;gap=5*mm;cw=(W-2*M-gap)/2
    ch=44*mm if len(items)>6 else 57*mm;y0=H-68*mm
    for i,(prompt,formula) in enumerate(items):
        col=i%2;row=i//2;x=M+col*(cw+gap);y=y0-row*(ch+4*mm)
        card(start_num+i,prompt,x,y,cw,ch,formula,3)

# Condense the detailed 5.1 sequence into five pages, retaining four questions
# from each paired sub-part. Keep all five 5.2 pages. Total remains 20 pages.
compact_pages=[]
pair_titles=[
    ("5.1A-B Fractions to Decimals","Equivalent forms and division methods"),
    ("5.1C-D Fractions, Decimals and Percentages","Place value and percent meaning"),
    ("5.1E-F Percentage-Fraction Conversions","Simplifying and choosing efficient routes"),
    ("5.1G-H Comparing and Recurring Decimals","Common forms, ordering and denominator structure"),
    ("5.1I Review and Applications","Interpret, convert and justify"),
]
for pair_i,(a,b) in enumerate([(0,1),(2,3),(4,5),(6,7),(8,9)]):
    title,sub=pair_titles[pair_i]
    concept=pages[a][2]+" "+pages[b][2]
    compact_pages.append((title,sub,concept,pages[a][3][:4]+pages[b][3][:4]))
compact_pages.extend(pages[10:15])

q=21
for idx,page_data in enumerate(compact_pages,11):
    lesson_page(idx,*page_data,q);q+=len(page_data[3]);c.showPage()
c.save();print(OUT)
