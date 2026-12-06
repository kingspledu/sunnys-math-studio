# Sunny's Math Studio

브라우저에서 3.1–5.6의 18개 개념을 선택해 문제집, 정답지, LaTeX JSON을 생성합니다.

## 실행

`index.html`을 열고 범위·출력 종류·재현 번호를 선택한 다음 생성합니다. MathJax 렌더링 완료 후 인쇄에서 PDF로 저장합니다. 모든 핵심 실행 리소스는 로컬에 포함되어 인터넷 없이 동작합니다. 기존 PDF 목록 자동 표시는 HTTP 서버에서 동작합니다: `python -m http.server 8000`.

학생용 전체판: 180페이지, 1800문제. 정답지는 풀이 확인을 위해 페이지당 20개 답을 배치한 90페이지입니다. 개념·문제 번호로 두 판을 대응합니다. 같은 재현 번호는 전체/개별 선택과 관계없이 같은 문제를 생성합니다.

## PDF 일괄 재현

```
pip install playwright pypdf
python -m playwright install chromium
python resources/reproduce.py
```

위 스크립트는 브라우저와 동일한 생성기를 호출하고 페이지 수·수식 렌더링·문항 넘침을 검사합니다. 결과는 `downloads/`에 저장됩니다. HTML/CSS/JS 수정 후 다시 실행하면 PDF에 반영됩니다.

## 보존 자료와 버전

이 대화에서 이전에 생성한 180/36페이지 파일과 임시 Python 제작기는 현재 작업 공간에 남아 있지 않아 복구하지 못했습니다. 이 저장소의 확장판은 2판으로 재구성한 것입니다. 기존 1판과 개별 문항까지 동일하지 않습니다. 현재 찾을 수 있었던 원본 교재·해설 PDF와 Python 소스는 보존했습니다. 이전 소스는 `resources/build_sunnys_math_volume1*.py`에 있으며 원래 환경의 글꼴·ReportLab 의존성을 포함합니다. 웹 확장판의 재현 경로는 `reproduce.py`입니다.

## 파일 구성

- `app.js`: 고정 seed 문제·정답 생성, LaTeX 데이터 다운로드
- `style.css`: 웹 화면 및 A4 인쇄 스타일
- `assets/tex-svg.js`: MathJax 3.2.2, Apache-2.0 (라이선스 동봉)
- `resources/reproduce.py`: 자동 PDF 출력 및 검증
- `resources/questions-seed-311056.json`: 기본 데이터
- `downloads/`: PDF 결과물

GitHub Pages는 저장소 main 브랜치 루트에서 제공합니다. 외부 API, 비밀키, 로그인, 추적기는 사용하지 않습니다. 교재 자료는 사용자가 제공한 보존 자료이며 제3자 재사용 권한을 추가로 부여하지 않습니다.
