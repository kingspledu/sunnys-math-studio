from pathlib import Path
import re,json,types
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Table,TableStyle,Spacer,PageBreak,KeepTogether

HERE=Path(__file__).parent
SOURCE=HERE/'build_sunnys_math_volume1.py'
PREFIX=SOURCE.read_text(encoding='utf-8').split('styles=getSampleStyleSheet()',1)[0]
PREFIX=re.sub(r'ROOT=Path\(r".*?"\)\s*\nOUT=.*?\nPDF=.*?\n','ROOT=Path.cwd()\nOUT=ROOT\nPDF=ROOT/"unused.pdf"\n',PREFIX,count=1)
ns={'__file__': str(SOURCE)};exec(compile(PREFIX,str(SOURCE),'exec'),ns);data=types.SimpleNamespace(**ns)

# Reuse the stable vector math flowable without running the existing builders.
LAYOUT=HERE/'build_sunnys_math_volume1_twocol.py'
layout_text=LAYOUT.read_text(encoding='utf-8')
math_block=layout_text[layout_text.index('class MathText'):layout_text.index('def box',layout_text.index('class MathText'))]
math_ns={'Flowable':__import__('reportlab.platypus',fromlist=['Flowable']).Flowable,'re':re,'pdfmetrics':pdfmetrics}
exec(compile(math_block,str(LAYOUT),'exec'),math_ns);MathText=math_ns['MathText']

FONT_PATH=Path(r'C:\Windows\Fonts\malgun.ttf')
FONT='KoreanFont';pdfmetrics.registerFont(TTFont(FONT,str(FONT_PATH)))
NAVY=colors.HexColor('#10233F');TEAL=colors.HexColor('#168B80');PALE=colors.HexColor('#E8F2EE');INK=colors.HexColor('#152033');MUTED=colors.HexColor('#516071')
PW,PH=A4;M=10*mm;GAP=7*mm;COL=(PW-2*M-GAP)/2
S={
'unit':ParagraphStyle('unit',fontName=FONT,fontSize=18,leading=23,textColor=NAVY,spaceAfter=6),
'lesson':ParagraphStyle('lesson',fontName=FONT,fontSize=14,leading=18,textColor=NAVY,spaceAfter=4,keepWithNext=True),
'head':ParagraphStyle('head',fontName=FONT,fontSize=10,leading=14,textColor=colors.white),
'en':ParagraphStyle('en',fontName=FONT,fontSize=10,leading=16,textColor=INK,spaceAfter=3),
'ko':ParagraphStyle('ko',fontName=FONT,fontSize=10,leading=16,textColor=TEAL,spaceAfter=4),
'small':ParagraphStyle('small',fontName=FONT,fontSize=9,leading=13,textColor=MUTED),
}
def P(text,style='en'):return MathText(str(text),S[style])

CACHE_PATH=HERE/'Sunnys_Learning_Math_Volume_1_Korean_Translation.json'
cache=json.loads(CACHE_PATH.read_text(encoding='utf-8')) if CACHE_PATH.exists() else {}
glossary={
'natural number':'자연수','integer':'정수','rational number':'유리수','irrational number':'무리수',
'directed number':'부호가 있는 수','decimal':'소수','index':'지수','square root':'제곱근','cube root':'세제곱근',
'order of operations':'연산 순서','fraction':'분수','factor':'약수','multiple':'배수','prime factorisation':'소인수분해',
'highest common factor':'최대공약수','lowest common multiple':'최소공배수','coefficient':'계수','like terms':'동류항',
'expand':'전개하다','factorise':'인수분해하다','substitution':'대입','linear equation':'일차방정식',
'identity':'항등식','formula':'공식','percentage':'백분율','ratio':'비','direct proportion':'정비례','unitary method':'단위량 방법'}

manual={
'Types of Numbers':'수의 종류','Build a reliable number sense':'탄탄한 수 감각 기르기',
'Factors and Multiples':'약수와 배수','See the structure inside whole numbers':'정수 안의 구조 살펴보기',
'Introduction to Algebra':'대수 입문','Express patterns and situations efficiently':'규칙과 상황을 효율적으로 표현하기',
'Linear Equations and Formulae':'일차방정식과 공식','Preserve balance and reveal the unknown':'등식을 유지하며 미지수 구하기',
'Proportion':'비례','Compare quantities and scale relationships':'양을 비교하고 비례 관계 확장하기',
'1.1 Classifying Numbers':'1.1 수의 분류','1.2 Directed Numbers':'1.2 부호가 있는 수','1.3 Decimal Operations':'1.3 소수의 연산','1.4 Indices and Roots':'1.4 지수와 근','1.5 Order of Operations':'1.5 연산 순서','1.6 Fractions':'1.6 분수',
'2.1 Factors and Multiples':'2.1 약수와 배수','2.2 Prime Factorisation':'2.2 소인수분해','2.3 Highest Common Factor':'2.3 최대공약수','2.4 Lowest Common Multiple':'2.4 최소공배수','2.5 HCF in Context':'2.5 상황 속 최대공약수','2.6 LCM in Context':'2.6 상황 속 최소공배수',
'3.1 Terms, Coefficients and Like Terms':'3.1 항, 계수와 동류항','3.2 Simplifying Expressions':'3.2 식의 간단히 하기','3.3 Expanding a Single Bracket':'3.3 한 개의 괄호 전개','3.4 Factorising a Single Bracket':'3.4 한 개의 괄호로 인수분해','3.5 Substitution':'3.5 대입','3.6 Forming Expressions':'3.6 식 세우기',
'4.1 Mathematical Statements':'4.1 수학적 문장','4.2 One-Step Equations':'4.2 한 단계 방정식','4.3 Two-Step Equations':'4.3 두 단계 방정식','4.4 Multi-Term Equations':'4.4 여러 항이 있는 방정식','4.5 Equations from Context':'4.5 상황에서 방정식 세우기','4.6 Formulae and Rearrangement':'4.6 공식과 식의 변형',
'5.1 Fractions, Decimals and Percentages':'5.1 분수, 소수와 백분율','5.2 Percentage of an Amount':'5.2 어떤 양의 백분율','5.3 Percentage Increase and Decrease':'5.3 백분율 증가와 감소','5.4 Percentage Multipliers':'5.4 백분율 승수','5.5 Ratios':'5.5 비','5.6 Unitary Method and Direct Proportion':'5.6 단위량 방법과 정비례',
'A natural number is a positive counting number. Integers include negative whole numbers, zero and positive whole numbers. Rational numbers can be written as a fraction of integers; terminating and recurring decimals are rational. Irrational numbers cannot be written as such a fraction.':'자연수는 양의 세기 수이다. 정수에는 음의 정수, 0, 양의 정수가 포함된다. 유리수는 두 정수의 분수로 나타낼 수 있으며 유한소수와 순환소수는 유리수이다. 무리수는 이러한 분수로 나타낼 수 없다.',
'Use a number line or temperature model to interpret signed numbers. Adding a negative moves left. Subtracting a negative is equivalent to adding its positive. For multiplication and division, equal signs give a positive result and different signs give a negative result.':'수직선이나 온도 모형을 이용하여 부호가 있는 수를 해석한다. 음수를 더하면 왼쪽으로 이동한다. 음수를 빼는 것은 그 수의 양수를 더하는 것과 같다. 곱셈과 나눗셈에서는 부호가 같으면 양수, 다르면 음수가 된다.',
'Align decimal points for addition and subtraction. For multiplication, multiply as whole numbers and then restore the total number of decimal places. For division by a decimal, scale both numbers by the same power of ten until the divisor is whole.':'덧셈과 뺄셈에서는 소수점을 맞춘다. 곱셈에서는 정수처럼 계산한 뒤 전체 소수 자릿수를 되돌린다. 소수로 나눌 때에는 나누는 수가 정수가 될 때까지 두 수에 같은 10의 거듭제곱을 곱한다.',
'An index tells how many times a base is multiplied by itself. A square root reverses squaring, and a cube root reverses cubing. Learn common square and cube numbers so that exact roots can be recognised quickly.':'지수는 밑을 자기 자신과 몇 번 곱하는지를 나타낸다. 제곱근은 제곱의 역연산이고 세제곱근은 세제곱의 역연산이다. 자주 쓰는 제곱수와 세제곱수를 익혀 정확한 근을 빠르게 알아본다.',
'Use BIDMAS: Brackets, Indices, Division and Multiplication, then Addition and Subtraction. Division and multiplication have equal priority and are completed from left to right; the same applies to addition and subtraction.':'BIDMAS 순서, 즉 괄호, 지수, 나눗셈과 곱셈, 덧셈과 뺄셈의 순서로 계산한다. 나눗셈과 곱셈은 우선순위가 같아 왼쪽부터 계산하며, 덧셈과 뺄셈도 마찬가지이다.',
'Use a common denominator for addition and subtraction. Multiply numerators and denominators for multiplication. To divide by a fraction, multiply by its reciprocal. Convert mixed numbers to improper fractions before multiplying or dividing.':'분수의 덧셈과 뺄셈에서는 공통분모를 사용한다. 곱셈에서는 분자끼리, 분모끼리 곱한다. 분수로 나눌 때에는 그 역수를 곱한다. 대분수는 곱하거나 나누기 전에 가분수로 바꾼다.',
'A factor divides a number exactly. A multiple is produced by multiplying the number by an integer. Factor pairs provide a systematic way to list every factor without omission.':'약수는 어떤 수를 나머지 없이 나눈다. 배수는 그 수에 정수를 곱하여 만든다. 약수의 짝을 이용하면 빠짐없이 모든 약수를 체계적으로 나열할 수 있다.',
'A prime number has exactly two positive factors. Repeatedly split a composite number into factors until every branch is prime, then write repeated primes using index notation.':'소수는 양의 약수가 정확히 두 개인 수이다. 합성수를 모든 가지가 소수가 될 때까지 반복하여 인수로 나눈 뒤, 반복되는 소수는 지수 표기로 나타낸다.',
'The HCF is the greatest number dividing each given number. With prime factorisations, take only common primes and use the lowest power appearing in every number.':'최대공약수는 주어진 모든 수를 나누는 가장 큰 수이다. 소인수분해를 이용할 때에는 공통인 소인수만 선택하고 각 수에 나타난 가장 낮은 지수를 사용한다.',
'The LCM is the smallest positive number divisible by each given number. With prime factorisations, include every prime that appears and use its highest required power.':'최소공배수는 주어진 모든 수로 나누어지는 가장 작은 양의 수이다. 소인수분해를 이용할 때에는 나타나는 모든 소인수를 포함하고 필요한 가장 높은 지수를 사용한다.',
'HCF is used when dividing quantities into the largest identical groups or cutting lengths into the longest equal pieces with no remainder. Look for words such as largest, greatest and identical groups.':'양을 가장 큰 동일한 묶음으로 나누거나 길이를 나머지 없이 가장 긴 같은 조각으로 자를 때 최대공약수를 사용한다. 가장 큰, 최대, 동일한 묶음과 같은 표현에 주목한다.',
'LCM is used when repeating cycles must coincide or when finding the smallest quantity meeting several divisibility conditions. Look for next together, repeat and smallest possible.':'반복 주기가 다시 일치하는 때나 여러 나눗셈 조건을 만족하는 가장 작은 양을 구할 때 최소공배수를 사용한다. 다음에 함께, 반복, 가능한 가장 작은과 같은 표현에 주목한다.',
'A term is separated by plus or minus signs. The coefficient is the numerical multiplier of a variable. Like terms have exactly the same variable part, including powers.':'항은 덧셈 또는 뺄셈 기호로 구분된다. 계수는 문자에 곱해진 수이다. 동류항은 지수를 포함한 문자 부분이 완전히 같은 항이다.',
'Collect like terms by adding or subtracting their coefficients. Never combine terms with different variable parts. Keep the sign attached to each term.':'동류항의 계수를 더하거나 빼서 정리한다. 문자 부분이 다른 항끼리는 합치지 않는다. 각 항의 부호를 그 항과 함께 유지한다.',
'The distributive law multiplies the term outside a bracket by every term inside it. Pay particular attention when the outside multiplier is negative.':'분배법칙에서는 괄호 밖의 항을 괄호 안의 모든 항에 곱한다. 괄호 밖의 수가 음수일 때 특히 부호에 주의한다.',
'Factorising reverses expansion. Find the greatest common factor of all terms and place it outside a bracket; divide each term by that factor to form the bracket contents.':'인수분해는 전개의 역과정이다. 모든 항의 최대공약수를 찾아 괄호 밖에 놓고, 각 항을 그 인수로 나누어 괄호 안의 식을 만든다.',
'Substitution replaces variables with given values. Use brackets when inserting a negative number, then follow the order of operations.':'대입은 문자를 주어진 값으로 바꾸는 것이다. 음수를 대입할 때에는 괄호를 사용한 뒤 연산 순서에 따라 계산한다.',
'Translate words into algebra by identifying the changing quantity and the operations applied to it. A fixed amount becomes a constant; a repeated rate becomes a coefficient.':'변하는 양과 그 양에 적용되는 연산을 찾아 문장을 대수식으로 나타낸다. 고정된 양은 상수가 되고 반복되는 비율은 계수가 된다.',
'An expression has no equals sign. An equation states that two expressions are equal for particular values. An identity is true for every allowed value. A formula connects quantities in a general relationship.':'식에는 등호가 없다. 방정식은 특정한 값에서 두 식이 같음을 나타낸다. 항등식은 허용되는 모든 값에서 참이다. 공식은 여러 양 사이의 일반적인 관계를 나타낸다.',
'Use the inverse operation to isolate the variable while performing the same operation on both sides. Check by substituting the solution into the original equation.':'양변에 같은 연산을 하면서 역연산으로 문자를 한쪽에 남긴다. 구한 해를 원래 방정식에 대입하여 확인한다.',
'Undo operations in reverse order. Remove an added or subtracted constant first, then undo multiplication or division.':'연산이 적용된 순서의 반대로 되돌린다. 먼저 더하거나 뺀 상수를 없앤 다음 곱셈이나 나눗셈을 되돌린다.',
'Simplify each side first. If the variable appears on both sides, subtract the smaller variable term from both sides, then solve the resulting equation.':'먼저 양변을 각각 간단히 한다. 문자가 양변에 있으면 더 작은 문자항을 양변에서 빼고, 만들어진 방정식을 푼다.',
'Define the unknown, translate the relationships into an equation, solve, and interpret the answer in its original units. The equation must represent equality described in the situation.':'미지수를 정하고 관계를 방정식으로 나타낸 뒤 풀어서 원래 단위에 맞게 해석한다. 방정식은 상황에서 설명한 같음의 관계를 나타내야 한다.',
'To change the subject, treat the formula like an equation and use inverse operations on both sides. If the target variable occurs once, undo surrounding operations in reverse order.':'공식의 주인 문자를 바꾸려면 공식을 방정식처럼 다루고 양변에 역연산을 적용한다. 목표 문자가 한 번만 나타나면 그 문자를 둘러싼 연산을 반대 순서로 되돌린다.',
'Fractions, decimals and percentages can represent the same proportion. Divide numerator by denominator for a decimal; multiply a decimal by 100 for a percentage; write a percentage over 100 and simplify for a fraction.':'분수, 소수와 백분율은 같은 비율을 나타낼 수 있다. 소수로 바꿀 때에는 분자를 분모로 나누고, 백분율로 바꿀 때에는 소수에 100을 곱한다. 백분율은 100을 분모로 하는 분수로 쓴 뒤 약분한다.',
'Convert the percentage to a fraction or decimal and multiply by the amount. For mental methods, build from 10%, 5%, 1%, 25%, 50% or 75%.':'백분율을 분수나 소수로 바꾸어 주어진 양에 곱한다. 암산할 때에는 10%, 5%, 1%, 25%, 50%, 75%를 이용하여 구성한다.',
'Find the change, divide by the original amount, then multiply by 100. The denominator must be the original value. State whether the result is an increase or decrease.':'변화량을 구해 원래 양으로 나눈 뒤 100을 곱한다. 분모에는 반드시 원래 값을 사용한다. 결과가 증가인지 감소인지 밝힌다.',
'A multiplier combines the original amount and the change. Increase by p%: multiply by 1+p/100. Decrease by p%: multiply by 1-p/100. Repeated changes use repeated multiplication.':'승수는 원래 양과 변화량을 한 번에 반영한다. p% 증가하면 1+p/100을 곱하고 p% 감소하면 1-p/100을 곱한다. 변화가 반복되면 승수를 반복해서 곱한다.',
'A ratio compares quantities in the same order. Simplify by dividing every part by their common factor. To share an amount, find total parts, calculate one part, then multiply.':'비는 양들을 같은 순서로 비교한다. 모든 항을 공약수로 나누어 간단히 한다. 양을 비에 따라 나눌 때에는 전체 항의 수를 구하고 한 항의 값을 계산한 뒤 각각 곱한다.',
'The unitary method finds the value of one unit before scaling to the required quantity. In direct proportion, multiplying one quantity by a factor multiplies the other by the same factor.':'단위량 방법은 필요한 양으로 확대하기 전에 한 단위의 값을 먼저 구한다. 정비례에서는 한 양에 어떤 수를 곱하면 다른 양에도 같은 수를 곱한다.'
}

repls=[
('Which of these are integers','다음 중 정수인 것을 고르시오'),('Give one rational number strictly between','다음 두 수 사이에 있는 유리수 하나를 쓰시오:'),
('Any integer n can be written as','모든 정수 n은 다음과 같이 나타낼 수 있다:'),('a fraction of two integers with a non-zero denominator','분모가 0이 아닌 두 정수의 분수'),
('lies between them','두 수 사이에 있다'),('Since','왜냐하면'),('are not','정수가 아니다'),('is not','아니다'),
('A lift starts on floor','엘리베이터가 다음 층에서 출발하여'),('goes down','층 내려가고'),('floors and up','층 올라간다.'),('Where does it finish','어느 층에 도착하는가'),('it finishes on floor','도착한 층은'),
('Align decimal points','소수점을 맞추면'),('Write 12 as 12.000','12를 12.000으로 나타낸다'),('There are three decimal places in total','소수 자릿수는 모두 세 자리이므로'),('Scale both by 10','두 수에 모두 10을 곱하면'),
('to the power','의 거듭제곱'),('Find the square root of','다음 수의 제곱근을 구하시오:'),('Find the cube root of','다음 수의 세제곱근을 구하시오:'),('the square root is','제곱근은'),('the cube root is','세제곱근은'),
('Multiply first','곱셈을 먼저 하면'),('Bracket first','괄호를 먼저 계산하면'),('Bracket','괄호 계산'),('Division','나눗셈'),('Addition','덧셈'),('Multiplication','곱셈'),('Finally','마지막으로'),('Insert brackets into','괄호를 넣으시오:'),('to make the value','계산값이 다음 수가 되도록'),
('Divide numerator and denominator by their HCF','분자와 분모를 최대공약수로 나누면'),('Multiply by the reciprocal','역수를 곱하면'),('Cancel to get','약분하면'),('giving','따라서'),
('List all factors of','다음 수의 모든 약수를 쓰시오:'),('Write the first six positive multiples of','다음 수의 양의 배수 여섯 개를 쓰시오:'),('Is 132 a multiple of 11','132는 11의 배수인가'),('Find a number less than 30 with exactly six factors','약수가 정확히 6개인 30보다 작은 수를 구하시오'),
('as a product of prime factors','소인수의 곱으로 나타내시오'),('A number has prime factorisation','어떤 수의 소인수분해가 다음과 같다:'),('Find the number','그 수를 구하시오'),('has factors other than 1 and itself','1과 자기 자신 이외의 약수를 가지므로'),
('Common lowest powers give','공통 소인수의 가장 작은 지수를 택하면'),('Common prime powers are','공통으로 포함되는 소인수의 거듭제곱은'),('Could both be multiples of 12','두 수가 모두 12의 배수일 수 있는가'),('If both were multiples of 12','둘 다 12의 배수라면'),('would be at least 12','적어도 12가 되어야 한다'),
('Highest powers give','각 소인수의 가장 큰 지수를 택하면'),('No common prime factors','공통 소인수가 없으므로'),('For two positive integers','두 양의 정수에서는'),('product=HCF x LCM','두 수의 곱=최대공약수 x 최소공배수'),
('Cut 96 cm and 144 cm ribbons into equal longest pieces','96 cm와 144 cm 리본을 가장 긴 같은 길이의 조각으로 자른다'),('Find the piece length','조각의 길이를 구하시오'),('make identical maximum gift bags','내용이 같은 선물 봉지를 최대한 많이 만든다'),('How many bags','봉지는 몇 개인가'),('is tiled with the largest possible square tiles','가능한 가장 큰 정사각형 타일로 채운다'),('Find tile side and number of tiles','타일의 한 변과 개수를 구하시오'),
('Two lights flash every','두 전등이 각각 다음 간격으로 깜박인다:'),('When next together','다음에 동시에 작동하는 때를 구하시오'),('Three alarms ring every','세 알람이 각각 다음 간격으로 울린다:'),('Find next common interval','다음 공통 간격을 구하시오'),('can be arranged in rows of','다음 개수씩 줄을 맞추어 배열할 수 있는'),('Why is multiplying the repeat times not always the LCM','반복 주기를 곱한 값이 항상 최소공배수가 아닌 이유를 설명하시오'),
('List the terms in','다음 식의 항을 쓰시오:'),('State the coefficient of','다음 문자의 계수를 쓰시오:'),('Which are like terms','다음 중 동류항인 것을 고르시오'),('Multiplication is commutative','곱셈의 교환법칙에 따라'),('both terms have the same variable part','두 항의 문자 부분이 같다'),
('Collect a terms','a항을 정리하면'),('Collect b terms','b항을 정리하면'),('Constant remains','상수항은 그대로'),('Multiply both terms by','괄호 안의 두 항에 각각 곱하면'),('The HCF is','최대공약수는'),
('when x=','x='),('when a=','a='),('when p=','p='),('Substitute with brackets','괄호를 사용하여 대입하면'),('square units','제곱 단위'),
('Write an expression for','다음을 식으로 나타내시오:'),('three times x, then subtract 5','x의 3배에서 5를 뺀 수'),('A rectangle has length','직사각형의 길이는'),('and width','이고 너비는'),('Write its perimeter','둘레를 식으로 나타내시오'),('Write Jo\'s total','Jo의 전체 개수를 식으로 나타내시오'),
('It is an expression','등호가 없으므로 식이다'),('It is an equation','특정한 값에서 성립하므로 방정식이다'),('It is a formula','넓이와 반지름의 관계를 나타내는 공식이다'),('It is an identity','모든 허용값에서 성립하므로 항등식이다'),
('Subtract 13','양변에서 13을 빼면'),('Add 8','양변에 8을 더하면'),('Divide by 6','양변을 6으로 나누면'),('Multiply by 5','양변에 5를 곱하면'),('Subtract 2x','양변에서 2x를 빼면'),('Subtract 7','양변에서 7을 빼면'),('Divide by 3','양변을 3으로 나누면'),('Divide by 4','양변을 4로 나누면'),
('Let b be one book price','책 한 권의 가격을 b라 하자'),('Let t be ticket price','표 한 장의 가격을 t라 하자'),('Let width w, length w+3','너비를 w, 길이를 w+3이라 하자'),('Let original be x','원래 금액을 x라 하자'),('Each book costs','책 한 권의 가격은'),
('Make x the subject of','x에 관하여 정리하시오:'),('Make h the subject of','h에 관하여 정리하시오:'),('Make w the subject of','w에 관하여 정리하시오:'),('Subtract u','양변에서 u를 빼면'),('divide by a','양변을 a로 나누면'),('Multiply by 2 and divide by b','양변에 2를 곱한 뒤 b로 나누면'),('Subtract 2l','양변에서 2l을 빼면'),('Divide by 2','양변을 2로 나누면'),
('to a decimal and percentage','소수와 백분율로 바꾸시오'),('to a fraction in simplest form','가장 간단한 분수로 바꾸시오'),('to a decimal and fraction','소수와 분수로 바꾸시오'),('from least to greatest','작은 것부터 큰 것 순서로 배열하시오'),
('of 260','의 260'),('of 450','의 450'),('of 720','의 720'),('is what percentage of','은 다음 수의 몇 퍼센트인가:'),('A price rises from','가격이 다음 값에서'),('Population falls from','인구가 다음 값에서'),('A score improves from','점수가 다음 값에서'),('Does it return to the start','처음 값으로 돌아오는가'),('Overall it is 4% lower','전체적으로 처음보다 4% 작다'),
('Decrease 650 by 18%','650을 18% 감소시키시오'),('Increase 1200 by 4%','1200을 4% 증가시키시오'),('loses 12% each year','매년 가치가 12% 감소한다'),('Find value after two years','2년 뒤의 가치를 구하시오'),('After a 15% increase','15% 인상한 뒤'),('Find original','원래 값을 구하시오'),
('Share 280 in ratio 3:4','280을 3:4로 나누시오'),('Total 7 parts','전체는 7부분이고'),('Red:blue:green','빨강:파랑:초록'),('there are 40 counters','카운터가 40개 있다'),('Find each colour','각 색의 개수를 구하시오'),
('of rice costs','쌀의 가격이'),('Find cost of','다음 양의 가격을 구하시오:'),('A car travels','자동차가 이동한다:'),('At the same rate, how far on','같은 비율로 다음 연료를 사용하면 얼마나 이동하는가:'),('A recipe for 6 uses','6인분 조리법에는'),('How much for 14','14인분에는 얼마나 필요한가'),('is directly proportional to','는 다음 문자에 정비례한다:'),('One kg','1 kg의 가격'),('One litre gives','1리터당 이동 거리'),('Per person','1인당'),
('Classify each number as','각 수를 다음과 같이 분류하시오:'),('Classify','분류하시오:'),('Calculate','계산하시오:'),('Evaluate','값을 구하시오:'),('Find','구하시오:'),('Simplify fully','완전히 인수분해하시오:'),('Simplify','간단히 하시오:'),('Factorise fully','완전히 인수분해하시오:'),('Factorise','인수분해하시오:'),('Expand and simplify','전개하여 간단히 하시오:'),('Expand','전개하시오:'),('Solve','풀어라:'),('Convert','변환하시오:'),('Write','쓰시오:'),('Explain why','그 이유를 설명하시오:'),('Explain','설명하시오:'),('Make','다음 문자를 주인 문자로 만드시오:'),('Use','사용한다:'),('Multiply','곱한다:'),('Divide','나눈다:'),('Subtract','뺀다:'),('Add','더한다:'),('Therefore','따라서'),('Then','그다음'),('then','그다음'),('because','왜냐하면'),('so','따라서'),('is rational','은 유리수이다'),('is irrational','은 무리수이다'),('are integers','은 정수이다'),('is an integer','은 정수이다'),('are like terms','은 동류항이다'),('the coefficient is','계수는'),('The terms are','항은'),('The factors are','약수는'),('Pairs are','약수의 짝은'),('For example','예를 들어'),('Answer','답'),('Result','결과'),('Common denominator','공통분모'),('reciprocal','역수'),('original','원래 값'),('increase','증가'),('decrease','감소'),('percentage','백분율'),('price','가격'),('cost','비용'),('length','길이'),('width','너비'),('perimeter','둘레'),('area','넓이'),('parts','부분'),('one part','한 부분'),('minutes','분'),('seconds','초'),('metres','미터'),('metre','미터'),('litres','리터'),('litre','리터'),('counters','카운터'),('beads','구슬'),('bags','봉지'),('tickets','표'),('books','책'),('number','수'),('value','값'),('each','각각'),('same','같은'),('positive','양수'),('negative','음수'),('equal','같다'),('all','모든'),('when','일 때'),('and','그리고'),('or','또는'),('with','와 함께'),('from','에서'),('to','로'),('by','만큼'),('of','의'),('the',''),('a','')]

manual.update({
'Classify -4, 0, 0.125, square root of 25 and square root of 7.':'-4, 0, 0.125, 25의 제곱근, 7의 제곱근을 분류하시오.',
'-4 and 0 are integers and rational. 0.125=1/8 is rational. The square root of 25 is 5, so it is natural, integer and rational. The square root of 7 is irrational.':'-4와 0은 정수이면서 유리수이다. 0.125=1/8이므로 유리수이다. 25의 제곱근은 5이므로 자연수, 정수, 유리수에 해당한다. 7의 제곱근은 무리수이다.',
'Classify each number as natural, integer, rational or irrational: 12, -3/4, 0.333..., square root of 11.':'12, -3/4, 0.333..., 11의 제곱근을 각각 자연수, 정수, 유리수 또는 무리수로 분류하시오.',
'12 is natural, integer and rational. -3/4 and 0.333... are rational. The square root of 11 is irrational.':'12는 자연수이면서 정수이고 유리수이다. -3/4와 0.333...은 유리수이다. 11의 제곱근은 무리수이다.',
'Which of these are integers: -8, 2.6, 15/3, square root of 36, square root of 3?':'-8, 2.6, 15/3, 36의 제곱근, 3의 제곱근 중 정수를 모두 고르시오.',
'-8, 15/3=5 and square root of 36=6 are integers. 2.6 and square root of 3 are not.':'-8, 15/3=5, 36의 제곱근=6은 정수이다. 2.6과 3의 제곱근은 정수가 아니다.',
'Give one rational number strictly between 2/5 and 1/2.':'2/5와 1/2 사이에 있는 유리수 하나를 쓰시오.',
'For example, 9/20. Since 2/5=8/20 and 1/2=10/20, 9/20 lies between them.':'예를 들어 9/20이다. 2/5=8/20이고 1/2=10/20이므로 9/20은 두 수 사이에 있다.',
'Explain why every integer is rational.':'모든 정수가 유리수인 이유를 설명하시오.',
'Any integer n can be written as n/1, a fraction of two integers with a non-zero denominator.':'모든 정수 n은 n/1로 나타낼 수 있다. 이는 분모가 0이 아닌 두 정수의 분수이므로 유리수이다.'
})

manual.update({
'Evaluate -7-(-12)+3.':'-7-(-12)+3의 값을 구하시오.',
'Subtracting -12 is adding 12: -7+12+3=5+3=8.':'-12를 빼는 것은 12를 더하는 것과 같다. 따라서 -7+12+3=5+3=8이다.',
'Calculate -9+14-6.':'-9+14-6을 계산하시오.','-9+14=5, and 5-6=-1.':'-9+14=5이고 5-6=-1이므로 답은 -1이다.',
'Calculate 18-(-5)-11.':'18-(-5)-11을 계산하시오.','18-(-5)=23, then 23-11=12.':'18-(-5)=23이고 23-11=12이므로 답은 12이다.',
'Evaluate (-6)(-4)+(-9).':'(-6)(-4)+(-9)의 값을 구하시오.','(-6)(-4)=24 because equal signs give positive. Then 24-9=15.':'같은 부호의 곱은 양수이므로 (-6)(-4)=24이다. 따라서 24-9=15이다.',
'A lift starts on floor 3, goes down 8 floors and up 5. Where does it finish?':'엘리베이터가 3층에서 출발하여 8개 층을 내려간 뒤 5개 층을 올라갔다. 어느 층에 도착하는가?',
'3-8+5=-5+5=0, so it finishes on floor 0.':'3-8+5=-5+5=0이므로 0층에 도착한다.',
'Calculate 4.08 divided by 0.12.':'4.08÷0.12를 계산하시오.','Multiply both numbers by 100: 408 divided by 12=34.':'두 수에 모두 100을 곱하면 408÷12=34이므로 답은 34이다.',
'Calculate 7.35+0.806.':'7.35+0.806을 계산하시오.','Align decimal points: 7.350+0.806=8.156.':'소수점을 맞추어 계산하면 7.350+0.806=8.156이다.',
'Calculate 12-3.487.':'12-3.487을 계산하시오.','Write 12 as 12.000. Then 12.000-3.487=8.513.':'12를 12.000으로 나타내면 12.000-3.487=8.513이다.',
'Calculate 2.4 x 0.35.':'2.4×0.35를 계산하시오.','24x35=840. There are three decimal places in total, so the result is 0.840=0.84.':'24×35=840이고 소수 자릿수는 모두 세 자리이므로 0.840=0.84이다.',
'Calculate 6.72 divided by 0.8.':'6.72÷0.8을 계산하시오.','Scale both by 10: 67.2 divided by 8=8.4.':'두 수에 모두 10을 곱하면 67.2÷8=8.4이다.',
'Evaluate 3 cubed + square root of 81.':'3의 세제곱과 81의 제곱근의 합을 구하시오.','3 cubed=27 and the square root of 81=9. Therefore 27+9=36.':'3의 세제곱은 27이고 81의 제곱근은 9이므로 27+9=36이다.',
'Evaluate 2 to the power 5.':'2의 5제곱을 구하시오.','2x2x2x2x2=32.':'2×2×2×2×2=32이다.',
'Find the square root of 196.':'196의 제곱근을 구하시오.','14x14=196, so the square root is 14.':'14×14=196이므로 제곱근은 14이다.',
'Find the cube root of 216.':'216의 세제곱근을 구하시오.','6x6x6=216, so the cube root is 6.':'6×6×6=216이므로 세제곱근은 6이다.',
'Evaluate 5 squared - 2 cubed.':'5의 제곱에서 2의 세제곱을 뺀 값을 구하시오.','5 squared=25 and 2 cubed=8, so 25-8=17.':'5의 제곱은 25이고 2의 세제곱은 8이므로 25-8=17이다.',
'Evaluate 24 divided by 3 x (5-2)+2 squared.':'24÷3×(5-2)+2의 제곱을 계산하시오.',
'Bracket first: 5-2=3. Index: 2 squared=4. Division and multiplication left to right: 24 divided by 3 x3=8x3=24. Finally 24+4=28.':'괄호부터 계산하면 5-2=3이고 2의 제곱은 4이다. 나눗셈과 곱셈을 왼쪽부터 계산하면 24÷3×3=8×3=24이다. 마지막으로 24+4=28이다.',
'Evaluate 7+3x8.':'7+3×8을 계산하시오.','Multiply first: 3x8=24, so 7+24=31.':'곱셈을 먼저 하면 3×8=24이므로 7+24=31이다.',
'Evaluate (18-6) divided by 3+5.':'(18-6)÷3+5를 계산하시오.','Bracket: 12. Division: 12/3=4. Addition: 4+5=9.':'괄호를 계산하면 12, 나눗셈을 하면 12/3=4, 덧셈을 하면 4+5=9이다.',
'Evaluate 4 squared-2(3+5).':'4의 제곱-2(3+5)를 계산하시오.','Index: 16. Bracket: 8. Multiplication: 2x8=16. Therefore 16-16=0.':'4의 제곱은 16이고 괄호 안은 8이다. 2×8=16이므로 16-16=0이다.',
'Insert brackets into 8+4x3 to make the value 36.':'8+4×3의 값이 36이 되도록 괄호를 넣으시오.','(8+4)x3=12x3=36.':'(8+4)×3=12×3=36이다.',
'Calculate 2 1/4 divided by 3/5.':'2 1/4÷3/5를 계산하시오.','2 1/4=9/4. Multiply by the reciprocal: 9/4 x 5/3=45/12=15/4=3 3/4.':'2 1/4=9/4이다. 역수를 곱하면 9/4×5/3=45/12=15/4=3 3/4이다.',
'Simplify 42/56.':'42/56을 기약분수로 나타내시오.','Divide numerator and denominator by their HCF, 14: 42/56=3/4.':'분자와 분모를 최대공약수 14로 나누면 42/56=3/4이다.',
'Calculate 5/6-1/4.':'5/6-1/4를 계산하시오.','Common denominator 12: 10/12-3/12=7/12.':'공통분모를 12로 맞추면 10/12-3/12=7/12이다.',
'Calculate 3/7 x 14/15.':'3/7×14/15를 계산하시오.','Cancel 14/7=2 and 3/15=1/5, giving 2/5.':'14/7=2, 3/15=1/5로 약분하면 2/5이다.',
'Calculate 4/9 divided by 8/27.':'4/9÷8/27을 계산하시오.','Multiply by reciprocal: 4/9 x27/8. Cancel to get 3/2=1 1/2.':'역수를 곱하면 4/9×27/8이고, 약분하면 3/2=1 1/2이다.'
})

def protect(text):
    held=[]
    patterns=[r'(?<!\w)-?\d+\s+\d+/\d+',r'(?<!\w)-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\))/-?(?:\d+(?:\.\d+)?|[A-Za-z]|\([^)]+\))',r'\b(?:square|cube) root of\s+[A-Za-z0-9.()]+',r'\b[A-Za-z0-9.()]+\s+(?:squared|cubed)\b',r'\b[A-Za-z]\s*=\s*[^,.]+']
    s=text
    for pat in patterns:
        s=re.sub(pat,lambda m:(held.append(m.group(0)) or f' MATHKEEP{len(held)-1} '),s,flags=re.I)
    return s,held
def restore(text,held):
    for i,v in enumerate(held):text=re.sub(rf'MATHKEEP\s*{i}',v,text,flags=re.I)
    return text
def translate_one(text):
    text=str(text)
    if text in manual:return manual[text]
    safe,held=protect(text)
    ko=safe
    for en,kr in sorted(glossary.items(),key=lambda x:-len(x[0])):ko=re.sub(rf'\b{re.escape(en)}\b',kr,ko,flags=re.I)
    for en,kr in sorted(repls,key=lambda x:-len(x[0])):ko=re.sub(rf'\b{re.escape(en)}\b',kr,ko,flags=re.I)
    ko=restore(ko,held);ko=re.sub(r'\s+',' ',ko).strip()
    return ko

def pair(en,ko=None):return [P(en,'en'),P(ko if ko is not None else translate_one(en),'ko')]
def box(head,en,ko=None,color=TEAL):
    body=pair(en,ko);t=Table([[P(head,'head')],[body]],colWidths=[COL])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),color),('BOX',(0,0),(-1,-1),.4,color),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]));return t
def page(canvas,doc):
    canvas.saveState();canvas.setStrokeColor(colors.HexColor('#D8E0DF'));canvas.line(PW/2,M,PW/2,PH-M)
    canvas.setFont(FONT,8);canvas.setFillColor(MUTED);canvas.drawString(M,5*mm,"SUNNY'S LEARNING MATH | 한영 해설지");canvas.drawRightString(PW-M,5*mm,str(doc.page));canvas.restoreState()
class Doc(BaseDocTemplate):
    def __init__(self,path):
        super().__init__(str(path),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=M,bottomMargin=M,title="Sunny's Learning Math Volume 1 - English Korean Solutions")
        self.addPageTemplates([PageTemplate(id='two',frames=[Frame(M,M,COL,PH-2*M,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0),Frame(M+COL+GAP,M,COL,PH-2*M,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=page)])

story=[];qnum=0
story += [P("SUNNY'S LEARNING MATH",'unit'),P('VOLUME 1 | ENGLISH-KOREAN BILINGUAL SOLUTIONS','lesson'),P('영어-한국어 병기 해설지','ko'),box('HOW TO USE | 활용 방법','Read the English statement first, then use the Korean line to check meaning. Mathematical values and symbols are preserved.','영어 문장을 먼저 읽고 한국어 문장으로 의미를 확인하세요. 수학적 값과 기호는 원문 그대로 유지했습니다.',NAVY),PageBreak()]
for u in data.units:
    story += [P(f"UNIT {u['n']}  {u['title']}",'unit'),P(translate_one(u['title']),'ko'),P(u['subtitle'],'en'),P(translate_one(u['subtitle']),'ko'),Spacer(1,3*mm)]
    for lesson in u['lessons']:
        story += [P(lesson['title'],'lesson'),P(translate_one(lesson['title']),'ko'),box('CONCEPT | 개념',lesson['explain']),Spacer(1,2*mm)]
        exq,exa=lesson['example'];story += [box('WORKED EXAMPLE | 풀이 예제',f"Question: {exq}\nSolution: {exa}",f"문제: {translate_one(exq)}\n풀이: {translate_one(exa)}",NAVY),Spacer(1,2.5*mm)]
        for q,a in lesson['questions']:
            qnum+=1;story += [KeepTogether([box(f'QUESTION {qnum} | 문제 {qnum}',q),box('ANSWER AND REASONING | 정답 및 해설',a,color=NAVY),Spacer(1,2.5*mm)])]
    story += [PageBreak()]
OUT=HERE/'Sunnys_Learning_Math_Volume_1_Korean_English_Solutions.pdf';Doc(OUT).build(story)
CACHE_PATH.write_text(json.dumps(cache,ensure_ascii=False,indent=2),encoding='utf-8')
print(OUT)
