# Sunny’s Learning Math

[공개 교재 자료실](https://kingspledu.github.io/sunnys-math-studio/archive/) · [브라우저 문제집 생성기](https://kingspledu.github.io/sunnys-math-studio/)

자료실에 PDF 23개와 1권의 30개 개념에 대응하는 Khan Academy 학습 링크를 제공합니다. 브라우저에서는 3.1–5.6의 18개 개념으로 문제집, 정답지, LaTeX JSON을 생성합니다.

## 실행

`index.html`을 열고 범위·출력 종류·재현 번호를 선택한 다음 생성합니다. MathJax 렌더링 완료 후 인쇄에서 PDF로 저장합니다. 모든 핵심 실행 리소스는 로컬에 포함되어 인터넷 없이 동작합니다.

학생용 전체판: 180페이지, 1800문제. 정답지는 풀이 확인을 위해 페이지당 20개 답을 배치한 90페이지입니다. 개념·문제 번호로 두 판을 대응합니다. 같은 재현 번호는 전체/개별 선택과 관계없이 같은 문제를 생성합니다.

## PDF 일괄 재현

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

1권과 인쇄용 연습지는 Python 3.12와 Windows에 설치된 Arial, Arial Bold, 맑은 고딕을 사용합니다.

```powershell
.venv\Scripts\python resources/rebuild_printables.py --output rebuild/printables
```

`rebuild/printables/pdf/`에 14개 PDF를 생성합니다. 다른 출력 폴더를 지정해 반복 실행할 수 있습니다. 상세 5.1–5.2 교재용 수식 이미지를 함께 제공합니다. 수식을 추가할 때는 MiKTeX의 `pdflatex.exe`가 필요합니다. 설치 경로가 다르면 빌더의 `LATEX_ENGINE`을 수정합니다.

웹 확장판은 다음과 같이 생성합니다.

```powershell
.venv\Scripts\python -m playwright install chromium
.venv\Scripts\python resources/reproduce.py --output rebuild/web
```

`rebuild/web/`에 PDF 두 개와 미리보기, 기본 재현 번호 `311056`의 문항 JSON을 출력합니다. 페이지 수와 문항 수, 수식 오류, 문항 넘침을 검사합니다.

## 보존 자료와 버전

[제작 이력과 보존 범위](archive/production-notes.md)에 재생성 가능한 판본과 PDF로 보존한 판본을 기록했습니다.

## 파일 구성

- `app.js`: 고정 seed 문제·정답 생성, LaTeX 데이터 다운로드
- `style.css`: 웹 화면 및 A4 인쇄 스타일
- `assets/tex-svg.js`: MathJax 3.2.2, Apache-2.0 (라이선스 동봉)
- `resources/reproduce.py`: 자동 PDF 출력 및 검증
- `resources/questions-seed-311056.json`: 기본 데이터
- `downloads/`, `archive/pdf/`: PDF 결과물
- `archive/manifest.json`: 페이지 수, SHA-256, 생성기 대응 표
- `archive/curriculum.json`: 1권 학습 목차와 Khan Academy 링크
- `resources/worksheet-builders/`: 추가 연습지 생성 코드와 수식 이미지
- `resources/Sunnys_Learning_Math_Volume_1_Korean_Translation.json`: 1권 번역 데이터

PDF나 목차를 변경한 뒤 `python resources/build_archive_index.py`로 공개 목록을 갱신합니다.

GitHub Pages는 저장소 main 브랜치 루트에서 제공합니다. 외부 API, 비밀키, 로그인, 추적기는 사용하지 않습니다. 교재 자료는 사용자가 제공한 보존 자료이며 제3자 재사용 권한을 추가로 부여하지 않습니다.
