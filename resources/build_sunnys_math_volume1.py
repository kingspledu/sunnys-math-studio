from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether, ListFlowable, ListItem
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

ROOT=Path(r"G:\내 드라이브\유튜브 채널 제작소 파일공유\독서탐험대\_python\웹페이지 교재")
OUT=ROOT/"output"/"pdf"; OUT.mkdir(parents=True,exist_ok=True)
PDF=OUT/"Sunnys_Learning_Math_Volume_1.pdf"
font="Helvetica"
for f in [Path(r"C:\Windows\Fonts\arial.ttf"),Path(r"C:\Windows\Fonts\segoeui.ttf")]:
    if f.exists(): pdfmetrics.registerFont(TTFont("BookFont",str(f)));font="BookFont";break
NAVY=colors.HexColor('#10233F');TEAL=colors.HexColor('#168B80');GOLD=colors.HexColor('#EDB44B');PALE=colors.HexColor('#E8F2EE');INK=colors.HexColor('#152033');LINE=colors.HexColor('#C9D4D3')

def L(title,explain,exq,exa,questions): return dict(title=title,explain=explain,example=(exq,exa),questions=questions)
def Q(q,s): return (q,s)
units=[
dict(n=1,title="Types of Numbers",subtitle="Build a reliable number sense",lessons=[
L("1.1 Classifying Numbers","A natural number is a positive counting number. Integers include negative whole numbers, zero and positive whole numbers. Rational numbers can be written as a fraction of integers; terminating and recurring decimals are rational. Irrational numbers cannot be written as such a fraction.","Classify -4, 0, 0.125, square root of 25 and square root of 7.","-4 and 0 are integers and rational. 0.125=1/8 is rational. The square root of 25 is 5, so it is natural, integer and rational. The square root of 7 is irrational.",[
Q("Classify each number as natural, integer, rational or irrational: 12, -3/4, 0.333..., square root of 11.","12 is natural, integer and rational. -3/4 and 0.333... are rational. The square root of 11 is irrational."),
Q("Which of these are integers: -8, 2.6, 15/3, square root of 36, square root of 3?","-8, 15/3=5 and square root of 36=6 are integers. 2.6 and square root of 3 are not."),
Q("Give one rational number strictly between 2/5 and 1/2.","For example, 9/20. Since 2/5=8/20 and 1/2=10/20, 9/20 lies between them."),
Q("Explain why every integer is rational.","Any integer n can be written as n/1, a fraction of two integers with a non-zero denominator.")]),
L("1.2 Directed Numbers","Use a number line or temperature model to interpret signed numbers. Adding a negative moves left. Subtracting a negative is equivalent to adding its positive. For multiplication and division, equal signs give a positive result and different signs give a negative result.","Evaluate -7-(-12)+3.","Subtracting -12 is adding 12: -7+12+3=5+3=8.",[
Q("Calculate -9+14-6.","-9+14=5, and 5-6=-1."),Q("Calculate 18-(-5)-11.","18-(-5)=23, then 23-11=12."),Q("Evaluate (-6)(-4)+(-9).","(-6)(-4)=24 because equal signs give positive. Then 24-9=15."),Q("A lift starts on floor 3, goes down 8 floors and up 5. Where does it finish?","3-8+5=-5+5=0, so it finishes on floor 0.")]),
L("1.3 Decimal Operations","Align decimal points for addition and subtraction. For multiplication, multiply as whole numbers and then restore the total number of decimal places. For division by a decimal, scale both numbers by the same power of ten until the divisor is whole.","Calculate 4.08 divided by 0.12.","Multiply both numbers by 100: 408 divided by 12=34.",[
Q("Calculate 7.35+0.806.","Align decimal points: 7.350+0.806=8.156."),Q("Calculate 12-3.487.","Write 12 as 12.000. Then 12.000-3.487=8.513."),Q("Calculate 2.4 x 0.35.","24x35=840. There are three decimal places in total, so the result is 0.840=0.84."),Q("Calculate 6.72 divided by 0.8.","Scale both by 10: 67.2 divided by 8=8.4.")]),
L("1.4 Indices and Roots","An index tells how many times a base is multiplied by itself. A square root reverses squaring, and a cube root reverses cubing. Learn common square and cube numbers so that exact roots can be recognised quickly.","Evaluate 3 cubed + square root of 81.","3 cubed=27 and the square root of 81=9. Therefore 27+9=36.",[
Q("Evaluate 2 to the power 5.","2x2x2x2x2=32."),Q("Find the square root of 196.","14x14=196, so the square root is 14."),Q("Find the cube root of 216.","6x6x6=216, so the cube root is 6."),Q("Evaluate 5 squared - 2 cubed.","5 squared=25 and 2 cubed=8, so 25-8=17.")]),
L("1.5 Order of Operations","Use BIDMAS: Brackets, Indices, Division and Multiplication, then Addition and Subtraction. Division and multiplication have equal priority and are completed from left to right; the same applies to addition and subtraction.","Evaluate 24 divided by 3 x (5-2)+2 squared.","Bracket first: 5-2=3. Index: 2 squared=4. Division and multiplication left to right: 24 divided by 3 x3=8x3=24. Finally 24+4=28.",[
Q("Evaluate 7+3x8.","Multiply first: 3x8=24, so 7+24=31."),Q("Evaluate (18-6) divided by 3+5.","Bracket: 12. Division: 12/3=4. Addition: 4+5=9."),Q("Evaluate 4 squared-2(3+5).","Index: 16. Bracket: 8. Multiplication: 2x8=16. Therefore 16-16=0."),Q("Insert brackets into 8+4x3 to make the value 36.","(8+4)x3=12x3=36.")]),
L("1.6 Fractions","Use a common denominator for addition and subtraction. Multiply numerators and denominators for multiplication. To divide by a fraction, multiply by its reciprocal. Convert mixed numbers to improper fractions before multiplying or dividing.","Calculate 2 1/4 divided by 3/5.","2 1/4=9/4. Multiply by the reciprocal: 9/4 x 5/3=45/12=15/4=3 3/4.",[
Q("Simplify 42/56.","Divide numerator and denominator by their HCF, 14: 42/56=3/4."),Q("Calculate 5/6-1/4.","Common denominator 12: 10/12-3/12=7/12."),Q("Calculate 3/7 x 14/15.","Cancel 14/7=2 and 3/15=1/5, giving 2/5."),Q("Calculate 4/9 divided by 8/27.","Multiply by reciprocal: 4/9 x27/8. Cancel to get 3/2=1 1/2.")])]),
dict(n=2,title="Factors and Multiples",subtitle="See the structure inside whole numbers",lessons=[
L("2.1 Factors and Multiples","A factor divides a number exactly. A multiple is produced by multiplying the number by an integer. Factor pairs provide a systematic way to list every factor without omission.","List all factors of 36.","Use pairs: 1x36, 2x18, 3x12, 4x9 and 6x6. The factors are 1,2,3,4,6,9,12,18,36.",[
Q("List all factors of 48.","Pairs are 1x48,2x24,3x16,4x12,6x8. Factors: 1,2,3,4,6,8,12,16,24,48."),Q("Write the first six positive multiples of 7.","7,14,21,28,35,42."),Q("Is 132 a multiple of 11? Explain.","Yes. 132 divided by 11=12, an integer."),Q("Find a number less than 30 with exactly six factors.","For example 12, whose factors are 1,2,3,4,6,12.")]),
L("2.2 Prime Factorisation","A prime number has exactly two positive factors. Repeatedly split a composite number into factors until every branch is prime, then write repeated primes using index notation.","Write 540 as a product of prime factors.","540=54x10=(2x3 cubed? Check: 54=2x3 cubed? 54=2x27=2x3^3) and 10=2x5. Therefore 540=2 squared x3 cubed x5.",[
Q("Write 72 as a product of primes.","72=8x9=2 cubed x3 squared."),Q("Write 420 as a product of primes.","420=42x10=(2x3x7)(2x5)=2 squared x3x5x7."),Q("A number has prime factorisation 2 cubed x3x5 squared. Find the number.","8x3x25=600."),Q("Explain why 91 is not prime.","91=7x13, so it has factors other than 1 and itself.")]),
L("2.3 Highest Common Factor","The HCF is the greatest number dividing each given number. With prime factorisations, take only common primes and use the lowest power appearing in every number.","Find the HCF of 168 and 252.","168=2 cubed x3x7; 252=2 squared x3 squared x7. Common lowest powers give 2 squared x3x7=84.",[
Q("Find HCF(24,36).","24=2 cubed x3 and 36=2 squared x3 squared. HCF=2 squared x3=12."),Q("Find HCF(90,150).","90=2x3 squared x5 and 150=2x3x5 squared. HCF=2x3x5=30."),Q("Find HCF(48,72,120).","Common prime powers are 2 cubed x3=24."),Q("Two numbers have HCF 6. Could both be multiples of 12? Explain.","No. If both were multiples of 12, their HCF would be at least 12.")]),
L("2.4 Lowest Common Multiple","The LCM is the smallest positive number divisible by each given number. With prime factorisations, include every prime that appears and use its highest required power.","Find the LCM of 18 and 24.","18=2x3 squared; 24=2 cubed x3. Highest powers give 2 cubed x3 squared=72.",[
Q("Find LCM(8,12).","8=2 cubed and 12=2 squared x3. LCM=2 cubed x3=24."),Q("Find LCM(15,28).","15=3x5 and 28=2 squared x7. No common prime factors, so LCM=420."),Q("Find LCM(6,10,14).","Use 2x3x5x7=210."),Q("The HCF of two numbers is 4 and their product is 192. Find their LCM.","For two positive integers, product=HCF x LCM. LCM=192/4=48.")]),
L("2.5 HCF in Context","HCF is used when dividing quantities into the largest identical groups or cutting lengths into the longest equal pieces with no remainder. Look for words such as largest, greatest and identical groups.","84 red beads and 126 blue beads are packed into identical groups using all beads. Find the greatest number of groups.","The number of groups must divide both quantities. HCF(84,126)=42, so 42 groups can be made, each with 2 red and 3 blue beads.",[
Q("Cut 96 cm and 144 cm ribbons into equal longest pieces. Find the piece length.","HCF(96,144)=48, so each piece is 48 cm."),Q("60 apples and 84 oranges make identical maximum gift bags. How many bags?","HCF(60,84)=12, so 12 bags."),Q("A 72 by 108 cm board is tiled with the largest possible square tiles. Find tile side and number of tiles.","Side=HCF(72,108)=36 cm. Number=(72/36)(108/36)=2x3=6."),Q("Explain why HCF, not LCM, is used for maximum equal groups.","The group count or piece size must divide every original quantity; the largest common divisor meets that condition.")]),
L("2.6 LCM in Context","LCM is used when repeating cycles must coincide or when finding the smallest quantity meeting several divisibility conditions. Look for next together, repeat and smallest possible.","Buses leave every 18 and 30 minutes. They leave together at 09:00. When next together?","LCM(18,30)=90 minutes. Ninety minutes after 09:00 is 10:30.",[
Q("Two lights flash every 12 s and 20 s. When next together?","LCM(12,20)=60, so after 60 seconds."),Q("Three alarms ring every 8, 15 and 20 minutes. Find next common interval.","LCM=120 minutes."),Q("Find the smallest number of counters that can be arranged in rows of 6, 8 or 9.","LCM(6,8,9)=72 counters."),Q("Why is multiplying the repeat times not always the LCM?","Their product may include common factors more than once. The LCM uses only the highest necessary prime powers.")])]),
dict(n=3,title="Introduction to Algebra",subtitle="Express patterns and situations efficiently",lessons=[
L("3.1 Terms, Coefficients and Like Terms","A term is separated by plus or minus signs. The coefficient is the numerical multiplier of a variable. Like terms have exactly the same variable part, including powers.","Identify the terms and coefficients in 5x-3y+8.","The terms are 5x, -3y and 8. The coefficients of x and y are 5 and -3; 8 is a constant.",[
Q("List the terms in 7a+2b-11.","7a, 2b and -11."),Q("State the coefficient of p in 9-4p.","The coefficient is -4."),Q("Which are like terms: 3x, -5x squared, 8x, 2y?","3x and 8x are like terms."),Q("Explain why 4ab and -7ba are like terms.","Multiplication is commutative, so ab=ba; both terms have the same variable part ab.")]),
L("3.2 Simplifying Expressions","Collect like terms by adding or subtracting their coefficients. Never combine terms with different variable parts. Keep the sign attached to each term.","Simplify 7a-3b-2a+9b-4.","Collect a terms: 7a-2a=5a. Collect b terms: -3b+9b=6b. Constant remains -4. Answer: 5a+6b-4.",[
Q("Simplify 4x+9x-5.","13x-5."),Q("Simplify 8m-3n-5m+7n.","3m+4n."),Q("Simplify 6p-4+2-9p.","-3p-2."),Q("Simplify 3a+2b-a+5b-4a.","(3-1-4)a+(2+5)b=-2a+7b.")]),
L("3.3 Expanding a Single Bracket","The distributive law multiplies the term outside a bracket by every term inside it. Pay particular attention when the outside multiplier is negative.","Expand -3(2x-5).","Multiply both terms by -3: (-3)(2x)=-6x and (-3)(-5)=+15. Result: -6x+15.",[
Q("Expand 5(x+4).","5x+20."),Q("Expand 7(2a-3).","14a-21."),Q("Expand -4(y+6).","-4y-24."),Q("Expand and simplify 3(2x+5)+4x.","6x+15+4x=10x+15.")]),
L("3.4 Factorising a Single Bracket","Factorising reverses expansion. Find the greatest common factor of all terms and place it outside a bracket; divide each term by that factor to form the bracket contents.","Factorise 18x-24.","The HCF of 18x and 24 is 6. Divide each term by 6: 18x/6=3x and -24/6=-4. Therefore 18x-24=6(3x-4).",[
Q("Factorise 8x+20.","4(2x+5)."),Q("Factorise 15a-10.","5(3a-2)."),Q("Factorise 21m+14n.","7(3m+2n)."),Q("Factorise fully 12x squared-18x.","The HCF is 6x, giving 6x(2x-3).")]),
L("3.5 Substitution","Substitution replaces variables with given values. Use brackets when inserting a negative number, then follow the order of operations.","Find 3x squared-2y when x=-2 and y=5.","Substitute with brackets: 3(-2)^2-2(5)=3x4-10=12-10=2.",[
Q("Find 4a+7 when a=3.","4(3)+7=19."),Q("Find p squared-3q when p=5,q=4.","25-12=13."),Q("Find 2x squared+x when x=-3.","2(-3)^2+(-3)=18-3=15."),Q("If A=lw, find A when l=2.5 and w=4.8.","A=2.5x4.8=12 square units.")]),
L("3.6 Forming Expressions","Translate words into algebra by identifying the changing quantity and the operations applied to it. A fixed amount becomes a constant; a repeated rate becomes a coefficient.","A club charges $12 membership plus $4 per visit. Write the cost for v visits.","The fixed cost is 12 and the visit cost is 4v, so C=12+4v.",[
Q("Write an expression for 7 more than n.","n+7."),Q("Write an expression for three times x, then subtract 5.","3x-5."),Q("A rectangle has length x+4 and width x. Write its perimeter.","P=2(x+4)+2x=4x+8."),Q("Mina has m stickers. Jo has twice as many, then receives 3 more. Write Jo's total.","2m+3.")])]),
dict(n=4,title="Linear Equations and Formulae",subtitle="Preserve balance and reveal the unknown",lessons=[
L("4.1 Mathematical Statements","An expression has no equals sign. An equation states that two expressions are equal for particular values. An identity is true for every allowed value. A formula connects quantities in a general relationship.","Classify 3(x+2)=3x+6.","It is an identity because expansion makes both sides equal for every x.",[
Q("Classify 5x-7.","It is an expression."),Q("Classify 4x+1=17.","It is an equation, true for a particular x."),Q("Classify A=pi r squared.","It is a formula relating area and radius."),Q("Classify 2(a+5)=2a+10 and explain.","It is an identity because distributive expansion proves it for all a.")]),
L("4.2 One-Step Equations","Use the inverse operation to isolate the variable while performing the same operation on both sides. Check by substituting the solution into the original equation.","Solve x/7=-4.","Multiply both sides by 7: x=-28. Check: -28/7=-4.",[
Q("Solve x+13=29.","Subtract 13: x=16."),Q("Solve y-8=-3.","Add 8: y=5."),Q("Solve 6m=54.","Divide by 6: m=9."),Q("Solve p/5=7.","Multiply by 5: p=35.")]),
L("4.3 Two-Step Equations","Undo operations in reverse order. Remove an added or subtracted constant first, then undo multiplication or division.","Solve 5x-9=31.","Add 9: 5x=40. Divide by 5: x=8. Check: 40-9=31.",[
Q("Solve 3x+7=25.","3x=18, so x=6."),Q("Solve 4y-11=-3.","4y=8, so y=2."),Q("Solve x/6+5=9.","x/6=4, so x=24."),Q("Solve 7-2p=19.","-2p=12, so p=-6.")]),
L("4.4 Multi-Term Equations","Simplify each side first. If the variable appears on both sides, subtract the smaller variable term from both sides, then solve the resulting equation.","Solve 5x+7=2x+28.","Subtract 2x: 3x+7=28. Subtract 7: 3x=21. Divide by 3: x=7.",[
Q("Solve 7x-4=3x+20.","4x-4=20, so 4x=24 and x=6."),Q("Solve 4(x+2)=24.","Divide by 4: x+2=6, so x=4."),Q("Solve 3(2x-1)=4x+9.","6x-3=4x+9, so 2x=12 and x=6."),Q("Solve 5-2(x-3)=15.","Expand: 5-2x+6=15, so 11-2x=15, -2x=4, x=-2.")]),
L("4.5 Equations from Context","Define the unknown, translate the relationships into an equation, solve, and interpret the answer in its original units. The equation must represent equality described in the situation.","Four identical books and a $6 delivery fee cost $54. Find one book price.","Let b be one book price. 4b+6=54. Then 4b=48, so b=12. Each book costs $12.",[
Q("Three cinema tickets and a $5 fee cost $44. Find one ticket.","Let t be ticket price. 3t+5=44, so 3t=39 and t=$13."),Q("A number is doubled and 7 added to give 31. Find it.","2x+7=31, so 2x=24 and x=12."),Q("A rectangle has length 3 cm more than width and perimeter 30 cm. Find dimensions.","Let width w, length w+3. 2w+2(w+3)=30, so 4w=24, w=6 and length=9 cm."),Q("After spending $18, Ana has half her original money. Find the original amount.","Let original be x. x-18=x/2. Then x/2=18, so x=$36.")]),
L("4.6 Formulae and Rearrangement","To change the subject, treat the formula like an equation and use inverse operations on both sides. If the target variable occurs once, undo surrounding operations in reverse order.","Make t the subject of v=u+at.","Subtract u: v-u=at. Divide by a: t=(v-u)/a.",[
Q("Use C=2pi r to find C when r=4.","C=2pi(4)=8pi, approximately 25.1."),Q("Make x the subject of y=3x+5.","Subtract 5 and divide by 3: x=(y-5)/3."),Q("Make h the subject of A=bh/2.","Multiply by 2 and divide by b: h=2A/b."),Q("Make w the subject of P=2l+2w.","Subtract 2l: P-2l=2w. Divide by 2: w=(P-2l)/2=P/2-l.")])]),
dict(n=5,title="Proportion",subtitle="Compare quantities and scale relationships",lessons=[
L("5.1 Fractions, Decimals and Percentages","Fractions, decimals and percentages can represent the same proportion. Divide numerator by denominator for a decimal; multiply a decimal by 100 for a percentage; write a percentage over 100 and simplify for a fraction.","Convert 7/16 to a decimal and percentage.","7 divided by 16=0.4375. Multiply by 100: 43.75%.",[
Q("Convert 3/8 to a decimal and percentage.","3/8=0.375=37.5%."),Q("Convert 0.62 to a fraction in simplest form.","0.62=62/100=31/50."),Q("Convert 135% to a decimal and fraction.","135%=1.35=135/100=27/20."),Q("Order 0.58, 3/5 and 57% from least to greatest.","57%=0.57, 0.58, and 3/5=0.60. Order: 57%, 0.58, 3/5.")]),
L("5.2 Percentage of an Amount","Convert the percentage to a fraction or decimal and multiply by the amount. For mental methods, build from 10%, 5%, 1%, 25%, 50% or 75%.","Find 17.5% of 240.","10%=24, 5%=12 and 2.5%=6. Add: 24+12+6=42.",[
Q("Find 35% of 260.","0.35x260=91."),Q("Find 12% of 450.","10%=45 and 2%=9, so 54."),Q("Find 2.5% of 720.","2.5%=1/40, so 720/40=18."),Q("18 is what percentage of 72?","18/72=1/4=25%.")]),
L("5.3 Percentage Increase and Decrease","Find the change, divide by the original amount, then multiply by 100. The denominator must be the original value. State whether the result is an increase or decrease.","A value falls from 160 to 124. Find the percentage decrease.","Decrease=36. Divide by original: 36/160=0.225. Therefore the decrease is 22.5%.",[
Q("A price rises from $50 to $61. Find percentage increase.","Increase=11. 11/50x100%=22%."),Q("Population falls from 800 to 740. Find percentage decrease.","Decrease=60. 60/800=0.075, so 7.5%."),Q("A score improves from 32 to 40. Find percentage increase.","Increase=8. 8/32=0.25, so 25%."),Q("A price rises by 20% and then falls by 20%. Does it return to the start?","No. Starting at 100 gives 120, then 20% decrease gives 96. Overall it is 4% lower.")]),
L("5.4 Percentage Multipliers","A multiplier combines the original amount and the change. Increase by p%: multiply by 1+p/100. Decrease by p%: multiply by 1-p/100. Repeated changes use repeated multiplication.","Increase $480 by 7.5%.","Multiplier=1.075. New amount=480x1.075=$516.",[
Q("Decrease 650 by 18%.","Multiplier=0.82. 650x0.82=533."),Q("Increase 1200 by 4%.","1200x1.04=1248."),Q("A machine worth $20,000 loses 12% each year. Find value after two years.","20000x0.88 squared=15488."),Q("After a 15% increase, a price is $92. Find original.","Original x1.15=92, so original=92/1.15=$80.")]),
L("5.5 Ratios","A ratio compares quantities in the same order. Simplify by dividing every part by their common factor. To share an amount, find total parts, calculate one part, then multiply.","Share $360 in the ratio 2:3:4.","Total parts=9. One part=360/9=40. Shares are 80,120,160.",[
Q("Simplify 24:36.","Divide by 12: 2:3."),Q("Simplify 1.5:2.25.","Multiply by 100 or divide by 0.75: 2:3."),Q("Share 280 in ratio 3:4.","Total 7 parts; one part=40. Shares 120 and 160."),Q("Red:blue:green=2:5:3 and there are 40 counters. Find each colour.","10 parts, one part=4. Red=8, blue=20, green=12.")]),
L("5.6 Unitary Method and Direct Proportion","The unitary method finds the value of one unit before scaling to the required quantity. In direct proportion, multiplying one quantity by a factor multiplies the other by the same factor.","Seven metres of fabric cost $45.50. Find the cost of 12 metres.","One metre costs 45.50/7=$6.50. Twelve metres cost 12x6.50=$78.",[
Q("5 kg of rice costs $18.75. Find cost of 8 kg.","One kg=$3.75, so 8 kg=$30."),Q("A car travels 156 km on 12 L. At the same rate, how far on 17 L?","One litre gives 13 km, so 17 litres gives 221 km."),Q("A recipe for 6 uses 450 g flour. How much for 14?","Per person=75 g. For 14: 1050 g."),Q("y is directly proportional to x. When x=8,y=28. Find y when x=15.","y/x=28/8=3.5, so y=3.5x15=52.5.")])])]

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Cover',fontName=font,fontSize=31,leading=36,textColor=colors.white,spaceAfter=10))
styles.add(ParagraphStyle(name='CoverSub',fontName=font,fontSize=13,leading=20,textColor=colors.HexColor('#DCE9EE')))
styles.add(ParagraphStyle(name='Unit',fontName=font,fontSize=25,leading=30,textColor=NAVY,spaceAfter=8))
styles.add(ParagraphStyle(name='Lesson',fontName=font,fontSize=18,leading=23,textColor=NAVY,spaceAfter=8,keepWithNext=True))
styles.add(ParagraphStyle(name='H2x',fontName=font,fontSize=12.5,leading=17,textColor=TEAL,spaceBefore=7,spaceAfter=5,keepWithNext=True))
styles.add(ParagraphStyle(name='Bodyx',fontName=font,fontSize=9.4,leading=14.2,textColor=INK,spaceAfter=5))
styles.add(ParagraphStyle(name='Small',fontName=font,fontSize=7.8,leading=11,textColor=colors.HexColor('#5F6B7A')))
styles.add(ParagraphStyle(name='Q',fontName=font,fontSize=9.5,leading=14.5,textColor=INK,leftIndent=4,rightIndent=4))
styles.add(ParagraphStyle(name='QHead',fontName=font,fontSize=9.5,leading=13,textColor=colors.white))

def P(x,st='Bodyx'):
    x=str(x).replace('&','&amp;')
    return Paragraph(x,styles[st])
def box(head,body,color=TEAL):
    t=Table([[P(head,'QHead')],[P(body,'Q')]],colWidths=[170*mm]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),color),('BOX',(0,0),(-1,-1),.5,color),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]));return t
def footer(c,d):
    c.saveState();w,h=A4
    if d.page>1:
        c.setStrokeColor(LINE);c.line(20*mm,15*mm,w-20*mm,15*mm);c.setFont(font,7.3);c.setFillColor(colors.HexColor('#667085'));c.drawString(20*mm,9.5*mm,"SUNNY'S LEARNING MATH | VOLUME 1");c.drawRightString(w-20*mm,9.5*mm,str(d.page))
    c.restoreState()

story=[]
cover=Table([[Paragraph("SUNNY'S<br/>LEARNING MATH",styles['Cover'])],[Paragraph("VOLUME 1",styles['CoverSub'])],[Spacer(1,20*mm)],[Paragraph("Number and Algebra Foundations<br/>Units 1-5",styles['CoverSub'])],[Spacer(1,28*mm)],[Paragraph("30 concept lessons | 30 worked examples | 120 practice questions<br/>Complete step-by-step solutions",styles['CoverSub'])]],colWidths=[170*mm],rowHeights=[46*mm,16*mm,20*mm,30*mm,28*mm,28*mm]);cover.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('LEFTPADDING',(0,0),(-1,-1),15*mm),('RIGHTPADDING',(0,0),(-1,-1),15*mm),('TOPPADDING',(0,0),(-1,-1),11*mm),('VALIGN',(0,0),(-1,-1),'TOP')]))
story+=[cover,PageBreak(),P("Welcome to Volume 1",'Unit'),box("HOW THIS BOOK WORKS","Read the concept explanation, study the worked example, then attempt all four questions without looking at the solution section. Mark your work, correct every error in a different colour, and write one sentence explaining the cause of each mistake.",NAVY),P("Learning routine",'H2x')]
for s in ["1. Recall the rule from memory.","2. Cover the worked solution and reproduce it.","3. Complete Questions 1-2 for accuracy.","4. Complete Questions 3-4 for application and reasoning.","5. Check the full solution and record corrections."]:
    story.append(P(s))
story += [P("Book map",'H2x')]
rows=[[P("Unit",'QHead'),P("Topic",'QHead'),P("Lessons",'QHead'),P("Questions",'QHead')]]+[[P(str(u['n'])),P(u['title']),P(str(len(u['lessons']))),P(str(len(u['lessons'])*4))] for u in units]
t=Table(rows,colWidths=[22*mm,95*mm,26*mm,27*mm]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),TEAL),('GRID',(0,0),(-1,-1),.4,LINE),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),('LEFTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]));story += [t,PageBreak()]

qnum=0
for u in units:
    story += [P(f"UNIT {u['n']}",'Small'),P(u['title'],'Unit'),P(u['subtitle']),Spacer(1,4*mm),box("UNIT GOAL",f"Complete six focused lessons and 24 practice questions. Aim for at least 20 correct before moving on; revisit any lesson with more than one error.",NAVY),PageBreak()]
    for lesson in u['lessons']:
        story += [P(lesson['title'],'Lesson'),P("CONCEPT",'H2x'),P(lesson['explain']),box("WORKED EXAMPLE",f"<b>Question</b><br/>{lesson['example'][0]}<br/><br/><b>Solution</b><br/>{lesson['example'][1]}",NAVY),P("PRACTICE",'H2x')]
        for i,(q,s) in enumerate(lesson['questions'],1):
            qnum+=1; story += [box(f"QUESTION {qnum}  |  {lesson['title'].split()[0]}.{i}",q,TEAL),Spacer(1,3*mm)]
        story += [P("Show every important step. Include units where needed. Check that your answer satisfies the original question.",'Small'),PageBreak()]

story += [P("COMPLETE SOLUTIONS",'Unit'),box("HOW TO MARK","Award yourself credit only when the final answer and essential method are correct. A copied correction is not enough: close the solution and solve the question again from the beginning.",NAVY),PageBreak()]
qnum=0
solution_buffer=[]
for u in units:
    story += [P(f"UNIT {u['n']} SOLUTIONS",'Lesson')]
    for lesson in u['lessons']:
        first=True
        for q,s in lesson['questions']:
            qnum+=1
            solution_box=box(f"QUESTION {qnum}",f"<b>Answer and reasoning</b><br/>{s}",NAVY)
            if first:
                story += [KeepTogether([P(lesson['title'],'H2x'),solution_box,Spacer(1,3*mm)])]
                first=False
            else:
                story += [KeepTogether([solution_box,Spacer(1,3*mm)])]
        story += [Spacer(1,2*mm)]
    story += [PageBreak()]
story += [P("Volume 1 Progress Review",'Unit'),box("MASTERY CHECK","You have completed 30 concept lessons and 120 practice questions. A secure result is 102/120 (85%) or higher, with no lesson below 3/4. Reattempt incorrect questions after 48 hours using a blank page.",NAVY),P("Reflection prompts",'H2x')]
for x in ["Which three concepts are now strongest?","Which errors came from knowledge, method, arithmetic or reading?","Which five questions should be attempted again next week?","Can you explain one difficult solution aloud without notes?","What will you practise before starting Volume 2?"]: story.append(P(x))
story += [Spacer(1,15*mm),box("END OF VOLUME 1","Sunny's Learning Math | Number and Algebra Foundations | Units 1-5",TEAL)]

doc=SimpleDocTemplate(str(PDF),pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=18*mm,bottomMargin=20*mm,title="Sunny's Learning Math Volume 1",author="Sunny's Learning Math")
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(PDF)
