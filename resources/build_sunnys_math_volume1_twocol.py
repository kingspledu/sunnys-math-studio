from pathlib import Path
import types, re, hashlib, shutil
from PIL import Image, ImageDraw, ImageFont
_source_path=Path(__file__).with_name("build_sunnys_math_volume1.py")
_prefix=_source_path.read_text(encoding="utf-8").split("styles=getSampleStyleSheet()",1)[0]
_prefix=re.sub(r'ROOT=Path\(r".*?"\)\s*\nOUT=.*?\nPDF=.*?\n','ROOT=Path.cwd()\nOUT=ROOT/"output"/"pdf"\nPDF=OUT/"Sunnys_Learning_Math_Volume_1.pdf"\n',_prefix,count=1)
_ns={"__file__": str(_source_path)}
exec(compile(_prefix,str(_source_path),"exec"),_ns)
src=types.SimpleNamespace(**_ns)
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    PageBreak, NextPageTemplate, Table, TableStyle, KeepTogether, FrameBreak, Flowable)

ROOT=Path(__file__).parent
OUT=ROOT/"output"/"pdf";OUT.mkdir(parents=True,exist_ok=True)
SOL=OUT/"Sunnys_Learning_Math_Volume_1_Solutions.pdf"
WORK=OUT/"Sunnys_Learning_Math_Volume_1_Workbook.pdf"
font=src.font;NAVY=src.NAVY;TEAL=src.TEAL;PALE=src.PALE;INK=src.INK;LINE=src.LINE
PW,PH=A4;M=12*mm;GAP=8*mm;COL=(PW-2*M-GAP)/2;BODY_H=PH-2*M

S={
'cover':ParagraphStyle('cover',fontName=font,fontSize=34,leading=39,textColor=colors.white,spaceAfter=10),
'coversub':ParagraphStyle('coversub',fontName=font,fontSize=16,leading=22,textColor=colors.HexColor('#DCE9EE')),
'unit':ParagraphStyle('unit',fontName=font,fontSize=25,leading=30,textColor=NAVY,spaceAfter=10),
'lesson':ParagraphStyle('lesson',fontName=font,fontSize=21,leading=25,textColor=NAVY,spaceAfter=8,keepWithNext=True),
'h':ParagraphStyle('h',fontName=font,fontSize=14,leading=18,textColor=TEAL,spaceBefore=7,spaceAfter=4,keepWithNext=True),
'body':ParagraphStyle('body',fontName=font,fontSize=16.5,leading=30,textColor=INK,spaceAfter=8),
'small':ParagraphStyle('small',fontName=font,fontSize=14,leading=18,textColor=colors.HexColor('#5F6B7A')),
'white':ParagraphStyle('white',fontName=font,fontSize=14,leading=18,textColor=colors.white),
'box':ParagraphStyle('box',fontName=font,fontSize=16.5,leading=30,textColor=INK),
'solution':ParagraphStyle('solution',fontName=font,fontSize=14,leading=24,textColor=INK),
}
MATH_DIR=Path("tmp")/"pdfs"/"sunnys_math_glyphs"
MATH_DIR.mkdir(parents=True,exist_ok=True)
MATH_FONT=Path(r"C:\Windows\Fonts\arial.ttf")
def _mf(size): return ImageFont.truetype(str(MATH_FONT),size)
def _bbox(draw,text,font):
    b=draw.textbbox((0,0),text,font=font)
    return max(1,b[2]-b[0]),max(1,b[3]-b[1])
def _math_image(kind,*parts):
    key=hashlib.sha1((kind+"|"+"|".join(parts)).encode("utf-8")).hexdigest()[:16]
    path=MATH_DIR/f"{key}.png"
    if not path.exists():
        main=_mf(48); small=_mf(34); ink=(21,32,51)
        probe=Image.new("RGB",(10,10),(255,255,255));d=ImageDraw.Draw(probe)
        if kind=="frac":
            num,den=parts; nw,nh=_bbox(d,num,small);dw,dh=_bbox(d,den,small)
            w=max(nw,dw)+18;h=88;im=Image.new("RGB",(w,h),(255,255,255));dr=ImageDraw.Draw(im)
            dr.text(((w-nw)/2,0),num,font=small,fill=ink);dr.line((4,42,w-4,42),fill=ink,width=3);dr.text(((w-dw)/2,46),den,font=small,fill=ink)
        elif kind=="mixed":
            whole,num,den=parts;nw,nh=_bbox(d,num,small);dw,dh=_bbox(d,den,small);ww,wh=_bbox(d,whole,main)
            fw=max(nw,dw)+18;w=ww+8+fw;h=88;im=Image.new("RGB",(w,h),(255,255,255));dr=ImageDraw.Draw(im)
            dr.text((0,17),whole,font=main,fill=ink);x=ww+8;dr.text((x+(fw-nw)/2,0),num,font=small,fill=ink);dr.line((x+4,42,x+fw-4,42),fill=ink,width=3);dr.text((x+(fw-dw)/2,46),den,font=small,fill=ink)
        elif kind=="root":
            rad=parts[0];rw,rh=_bbox(d,rad,main);root="√";sw,sh=_bbox(d,root,main);w=sw+rw+10;h=66;im=Image.new("RGB",(w,h),(255,255,255));dr=ImageDraw.Draw(im)
            dr.text((0,8),root,font=main,fill=ink);dr.text((sw-2,8),rad,font=main,fill=ink);dr.line((sw-3,7,w-3,7),fill=ink,width=3)
        elif kind=="cuberoot":
            rad=parts[0];rw,rh=_bbox(d,rad,main);root="√";sw,sh=_bbox(d,root,main);w=sw+rw+14;h=68;im=Image.new("RGB",(w,h),(255,255,255));dr=ImageDraw.Draw(im)
            dr.text((0,0),"3",font=_mf(22),fill=ink);dr.text((7,9),root,font=main,fill=ink);dr.text((sw+5,9),rad,font=main,fill=ink);dr.line((sw+4,8,w-3,8),fill=ink,width=3)
        else:
            base,exp=parts;bw,bh=_bbox(d,base,main);ew,eh=_bbox(d,exp,small);w=bw+ew+6;h=66;im=Image.new("RGB",(w,h),(255,255,255));dr=ImageDraw.Draw(im)
            dr.text((0,14),base,font=main,fill=ink);dr.text((bw+3,0),exp,font=small,fill=ink)
        im.save(path)
    with Image.open(path) as im:
        iw,ih=im.size
    hp=26 if kind in ("frac","mixed") else 23;wp=max(7,hp*iw/ih)
    return f'<img src="{path.as_posix()}" width="{wp:.1f}" height="{hp:.1f}" valign="middle"/>'
def mathify(x):
    s=str(x);held=[]
    def keep(html): held.append(html);return f"@@M{len(held)-1}@@"
    s=re.sub(r'(?<![\w])(-?\d+)\s+(\d+)/(\d+)(?![\w])',lambda m:keep(_math_image("mixed",m.group(1),m.group(2),m.group(3))),s)
    s=re.sub(r'\bcube root of\s+([A-Za-z0-9.()]+)',lambda m:keep(_math_image("cuberoot",m.group(1))),s,flags=re.I)
    s=re.sub(r'\bsquare root of\s+([A-Za-z0-9.()]+)',lambda m:keep(_math_image("root",m.group(1))),s,flags=re.I)
    s=re.sub(r'\b([A-Za-z0-9.()]+)\s+squared\b',lambda m:keep(_math_image("power",m.group(1),"2")),s,flags=re.I)
    s=re.sub(r'\b([A-Za-z0-9.()]+)\s+cubed\b',lambda m:keep(_math_image("power",m.group(1),"3")),s,flags=re.I)
    s=re.sub(r'(?<![\w])(-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\)))/(-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\)))(?![\w])',lambda m:keep(_math_image("frac",m.group(1),m.group(2))),s)
    s=s.replace('&','&amp;')
    s=re.sub(r'(?<=\d)x(?=[\d(])|(?<=\))x(?=[\d(])','&#215;',s);s=s.replace(' x ',' &#215; ');s=re.sub(r'\bpi\b','&#960;',s,flags=re.I)
    for i,html in enumerate(held):s=s.replace(f"@@M{i}@@",html)
    return s
class MathText(Flowable):
    """Vector text with stacked fractions, radicals, and powers."""
    def __init__(self,text,style):
        super().__init__();self.raw=str(text);self.style=style;self.lines=[]
        self.fontName=style.fontName;self.fontSize=style.fontSize;self.leading=max(style.leading,style.fontSize*1.55)
        self.textColor=style.textColor;self.spaceAfter=style.spaceAfter;self.spaceBefore=style.spaceBefore
    def _clean(self,s):
        s=re.sub(r'<br\s*/?>','\n',s,flags=re.I);s=re.sub(r'</?b>','',s,flags=re.I)
        s=re.sub(r'\bcube root of\s+([A-Za-z0-9.()]+)',r'∛\1',s,flags=re.I)
        s=re.sub(r'\bsquare root of\s+([A-Za-z0-9.()]+)',r'√\1',s,flags=re.I)
        s=re.sub(r'\b([A-Za-z0-9.()]+)\s+squared\b',r'\1^2',s,flags=re.I)
        s=re.sub(r'\b([A-Za-z0-9.()]+)\s+cubed\b',r'\1^3',s,flags=re.I)
        s=re.sub(r'(?<=\d)x(?=[\d(])|(?<=\))x(?=[\d(])','×',s);s=s.replace(' x ',' × ')
        s=re.sub(r'\bpi\b','π',s,flags=re.I)
        s=re.sub(r'([=+×])',r' \1 ',s)
        s=re.sub(r'(?<![\w])(-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\))/-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\)))(?![\w])',r' \1 ',s)
        s='\n'.join(re.sub(r'[ \t]+',' ',part).strip() for part in s.split('\n'));return s
    def _kind(self,t):
        punct='';core=t
        while core and core[-1] in ',.;:?!':punct=core[-1]+punct;core=core[:-1]
        m=re.fullmatch(r'(-?\d+)\s+(\d+)/(\d+)',core)
        if m:return ('mixed',m.groups(),punct)
        m=re.fullmatch(r'(-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\)))/(-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\)))',core)
        if m:return ('frac',m.groups(),punct)
        m=re.fullmatch(r'(.+)\^([23])',core)
        if m:return ('power',m.groups(),punct)
        if core.startswith('√') and len(core)>1:return ('root',(core[1:],),punct)
        if core.startswith('∛') and len(core)>1:return ('cuberoot',(core[1:],),punct)
        return ('text',(core,),punct)
    def _width(self,t):
        k,p,pu=self._kind(t);fs=self.fontSize;small=fs*.72
        sw=pdfmetrics.stringWidth
        if k=='frac':w=max(sw(p[0],self.fontName,small),sw(p[1],self.fontName,small))+6
        elif k=='mixed':w=sw(p[0],self.fontName,fs)+3+max(sw(p[1],self.fontName,small),sw(p[2],self.fontName,small))+6
        elif k=='power':w=sw(p[0],self.fontName,fs)+sw(p[1],self.fontName,small)+1
        elif k in ('root','cuberoot'):w=sw('√',self.fontName,fs)+sw(p[0],self.fontName,fs)+5
        else:w=sw(p[0],self.fontName,fs)
        return w+sw(pu,self.fontName,fs)
    def wrap(self,availWidth,availHeight):
        self.width=availWidth;space=pdfmetrics.stringWidth(' ',self.fontName,self.fontSize);lines=[]
        for para in self._clean(self.raw).split('\n'):
            cur=[];used=0
            for tok in para.split():
                w=self._width(tok);add=w+(space if cur else 0)
                if cur and used+add>availWidth:lines.append(cur);cur=[tok];used=w
                else:cur.append(tok);used+=add
            lines.append(cur)
        self.lines=lines or [[]];self.height=len(self.lines)*self.leading
        return availWidth,self.height
    def _draw_token(self,c,t,x,base):
        k,p,pu=self._kind(t);fs=self.fontSize;small=fs*.72;sw=pdfmetrics.stringWidth;c.setFillColor(self.textColor)
        if k=='frac':
            a,b=p;w=max(sw(a,self.fontName,small),sw(b,self.fontName,small))+6
            c.setFont(self.fontName,small);c.drawString(x+(w-sw(a,self.fontName,small))/2,base+fs*.34,a);c.drawString(x+(w-sw(b,self.fontName,small))/2,base-fs*.48,b)
            c.setStrokeColor(self.textColor);c.setLineWidth(.8);c.line(x+1,base+fs*.18,x+w-1,base+fs*.18)
        elif k=='mixed':
            whole,a,b=p;c.setFont(self.fontName,fs);c.drawString(x,base,whole);x2=x+sw(whole,self.fontName,fs)+3;fw=max(sw(a,self.fontName,small),sw(b,self.fontName,small))+6
            c.setFont(self.fontName,small);c.drawString(x2+(fw-sw(a,self.fontName,small))/2,base+fs*.34,a);c.drawString(x2+(fw-sw(b,self.fontName,small))/2,base-fs*.48,b);c.setStrokeColor(self.textColor);c.line(x2+1,base+fs*.18,x2+fw-1,base+fs*.18);w=x2-x+fw
        elif k=='power':
            a,e=p;c.setFont(self.fontName,fs);c.drawString(x,base,a);w=sw(a,self.fontName,fs);c.setFont(self.fontName,small);c.drawString(x+w+1,base+fs*.52,e);w+=sw(e,self.fontName,small)+1
        elif k in ('root','cuberoot'):
            a=p[0];prefix='√';off=0
            if k=='cuberoot':c.setFont(self.fontName,small*.72);c.drawString(x,base+fs*.55,'3');off=4
            c.setFont(self.fontName,fs);c.drawString(x+off,base,prefix);rw=sw(prefix,self.fontName,fs);c.drawString(x+off+rw-1,base,a);w=off+rw+sw(a,self.fontName,fs);c.setStrokeColor(self.textColor);c.setLineWidth(.8);c.line(x+off+rw-2,base+fs*.92,x+w,base+fs*.92)
        else:
            c.setFont(self.fontName,fs);c.drawString(x,base,p[0]);w=sw(p[0],self.fontName,fs)
        if pu:c.setFont(self.fontName,fs);c.drawString(x+w,base,pu)
        return self._width(t)
    def draw(self):
        c=self.canv;space=pdfmetrics.stringWidth(' ',self.fontName,self.fontSize);y=self.height-self.fontSize
        for line in self.lines:
            x=0
            for i,t in enumerate(line):
                if i:x+=space
                x+=self._draw_token(c,t,x,y)
            y-=self.leading
def P(x,st='body'):return MathText(x,S[st])
def box(head,body,color=TEAL,width=COL,body_style='box'):
    t=Table([[P(head,'white')],[P(body,body_style)]],colWidths=[width])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),color),('BOX',(0,0),(-1,-1),.35,color),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]));return t
def ruled(height=24*mm,width=COL):
    rows=6;rh=height/rows
    t=Table([[''] for _ in range(rows)],colWidths=[width],rowHeights=[rh]*rows)
    t.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),.25,colors.HexColor('#B9C5C4')),('BOX',(0,0),(-1,-1),.35,colors.HexColor('#B9C5C4'))]));return t
def workbook_item(head,question,width=COL):
    t=Table([[P(head,'white')],[P(question,'box')],['']],colWidths=[width],rowHeights=[10*mm,33*mm,30*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(0,0),TEAL),('BOX',(0,0),(0,1),.55,TEAL),
        ('LEFTPADDING',(0,0),(0,1),9),('RIGHTPADDING',(0,0),(0,1),9),
        ('TOPPADDING',(0,0),(0,1),7),('BOTTOMPADDING',(0,0),(0,1),7),
        ('VALIGN',(0,0),(0,1),'TOP'),
        ('LEFTPADDING',(0,2),(0,2),0),('RIGHTPADDING',(0,2),(0,2),0),
        ('TOPPADDING',(0,2),(0,2),0),('BOTTOMPADDING',(0,2),(0,2),0),
    ]));return t

def page_decor(canvas,doc):
    canvas.saveState();canvas.setStrokeColor(LINE);canvas.setLineWidth(.35)
    canvas.line(PW/2,M,PW/2,PH-M)
    canvas.setFont(font,14);canvas.setFillColor(colors.HexColor('#667085'))
    canvas.drawString(M,5*mm,"SUNNY'S LEARNING MATH | VOLUME 1")
    canvas.drawRightString(PW-M,5*mm,str(doc.page));canvas.restoreState()
def full_decor(canvas,doc):
    canvas.saveState();canvas.setFont(font,14);canvas.setFillColor(colors.HexColor('#667085'));canvas.drawRightString(PW-M,5*mm,str(doc.page));canvas.restoreState()

class Book(BaseDocTemplate):
    def __init__(self,path,title):
        super().__init__(str(path),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=M,bottomMargin=M,title=title,author="Sunny's Learning Math")
        full=Frame(M,M,PW-2*M,BODY_H,id='full',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        left=Frame(M,M,COL,BODY_H,id='left',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        right=Frame(M+COL+GAP,M,COL,BODY_H,id='right',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id='Full',frames=[full],onPage=full_decor),PageTemplate(id='TwoCol',frames=[left,right],onPage=page_decor)])

def cover(kind):
    label="TEACHER SOLUTIONS" if kind=='solutions' else "STUDENT WORKBOOK"
    body=Table([[Paragraph("SUNNY'S<br/>LEARNING MATH",S['cover'])],[Paragraph("VOLUME 1",S['coversub'])],[Spacer(1,20*mm)],[Paragraph(label,S['coversub'])],[Paragraph("Number and Algebra Foundations | Units 1-5",S['coversub'])],[Spacer(1,50*mm)],[Paragraph("A4 two-column edition | 5 mm margins | 120 practice questions",S['coversub'])]],colWidths=[PW-2*M],rowHeights=[42*mm,15*mm,20*mm,20*mm,20*mm,50*mm,25*mm])
    body.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('LEFTPADDING',(0,0),(-1,-1),14*mm),('RIGHTPADDING',(0,0),(-1,-1),14*mm),('TOPPADDING',(0,0),(-1,-1),10*mm),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return [body,NextPageTemplate('TwoCol'),PageBreak()]

def build(path,kind):
    st=cover(kind)
    st += [P("BOOK MAP",'unit'),box("FORMAT",("This teacher edition includes each problem followed by its answer and reasoning." if kind=='solutions' else "Use the ruled space beneath each problem to show a complete method. The matching teacher edition uses the same question numbers."),NAVY)]
    for u in src.units:
        st += [Spacer(1,3*mm),P(f"UNIT {u['n']}  {u['title']}",'lesson'),P(f"Six concepts | 24 questions | {u['subtitle']}",'small')]
    st += [FrameBreak()]
    st += [P("WORKING STANDARD",'unit'),box("CHECKLIST","Write each important step. Keep signs and units visible. Simplify exact answers before rounding. Check the final result against the original conditions.",NAVY),Spacer(1,3*mm),P("TARGET",'h'),P("Aim for at least 20/24 in every unit. Reattempt any incorrect problem after reviewing its concept and worked example."),PageBreak()]
    qnum=0
    for u in src.units:
        st += [P(f"UNIT {u['n']}",'small'),P(u['title'],'unit'),P(u['subtitle']),box("UNIT TARGET","Complete six concepts and 24 questions. Keep a record of questions that need a second attempt.",NAVY),Spacer(1,3*mm),PageBreak()]
        for lesson in u['lessons']:
            if kind=='solutions':
                worked=[box("WORKED EXAMPLE",f"<b>Question</b><br/>{lesson['example'][0]}<br/><br/><b>Solution</b><br/>{lesson['example'][1]}",NAVY,body_style='solution')]
            else:
                worked=[workbook_item("WORKED EXAMPLE",lesson['example'][0])]
            st += [KeepTogether([P(lesson['title'],'lesson'),P("CONCEPT",'h'),P(lesson['explain'])]+worked+[Spacer(1,2*mm)])]
            for q,sol in lesson['questions']:
                qnum+=1
                if kind=='solutions':
                    item=[box(f"QUESTION {qnum}",q,TEAL),box("ANSWER AND REASONING",sol,NAVY,body_style='solution'),Spacer(1,2.2*mm)]
                else:
                    item=[workbook_item(f"QUESTION {qnum}",q),Spacer(1,2.2*mm)]
                st += [KeepTogether(item)]
            st += [Spacer(1,3*mm),PageBreak()]
    st += [P("VOLUME 1 REVIEW",'unit'),box("COMPLETION CHECK",("Use this edition to mark all 120 questions. For every error, identify whether the cause was concept, method, arithmetic or reading." if kind=='solutions' else "Record your score for each unit. Circle every question to retry, then complete it again on a blank sheet after 48 hours."),NAVY),Spacer(1,4*mm)]
    for u in src.units: st += [box(f"UNIT {u['n']}  {u['title']}","Score: ______ / 24     Questions to retry: ______________________________",TEAL),Spacer(1,3*mm)]
    Book(path,"Sunny's Learning Math Volume 1 - "+kind.title()).build(st)

build(SOL,'solutions')
build(WORK,'workbook')
print(SOL);print(WORK)
shutil.rmtree(MATH_DIR,ignore_errors=True)
