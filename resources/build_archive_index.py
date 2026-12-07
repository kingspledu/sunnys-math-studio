"""Create the static library index and PDF integrity manifest."""

from hashlib import sha256
import json
from pathlib import Path

import fitz


ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
PRACTICE = "resources/worksheet-builders/build_sunnys_math_"
VOLUME = "resources/build_sunnys_math_volume1"
PREFIX = "Sunnys_Learning_Math_"

# file suffix, display title, builder (empty for a preserved edition)
GROUPS = {
    "Volume 1 · 교재와 해설": [
        ("Volume_1_Workbook", "Volume 1 Workbook", VOLUME + "_twocol.py"),
        ("Volume_1_Solutions", "Volume 1 Solutions", VOLUME + "_twocol.py"),
        ("Volume_1_Korean_English_Solutions", "Volume 1 한영 병기 해설", VOLUME + "_bilingual.py"),
        ("Volume_1_Bilingual_Solutions", "Volume 1 한영 해설 보관판", ""),
    ],
    "3.1–5.6 · 웹 확장판": [
        ("Sunnys_Math_3.1-5.6_Expanded_Workbook", "Expanded Workbook · 1,800문항", "resources/reproduce.py"),
        ("Sunnys_Math_3.1-5.6_Answer_Key", "Expanded Workbook Answer Key", "resources/reproduce.py"),
    ],
    "1.2–1.3 · 정수와 소수": [
        ("1.2_1.3_Extra_30Q_Workbook", "Directed Numbers & Decimals · 30문항", PRACTICE + "1_2_1_3_extra.py"),
        ("1.2_1.3_Extra_30Q_Solutions", "Directed Numbers & Decimals · 30문항 해설", PRACTICE + "1_2_1_3_extra.py"),
        ("1.2_1.3_Advanced_20Q_Workbook", "Directed Numbers & Decimals · 심화 20문항", PRACTICE + "1_2_1_3_extra.py"),
        ("1.2_1.3_Advanced_20Q_Solutions", "Directed Numbers & Decimals · 심화 20문항 해설", PRACTICE + "1_2_1_3_extra.py"),
        ("1.2_1.3_Extra_Workbook", "Directed Numbers & Decimals · 첫 문제지", ""),
        ("1.2_1.3_Extra_Solutions", "Directed Numbers & Decimals · 첫 해설지", ""),
    ],
    "4.2–4.4 · 일차방정식": [
        ("4.2_to_4.4_30Q_Workbook", "One-Step, Two-Step & Multi-Term Equations · 30문항", PRACTICE + "4_2_to_4_4_workbook.py"),
        ("Linear_Equations_100_Problems", "Linear Equations · 계수 1과 상수항 / 계수만 있는 식 100문항", PRACTICE + "linear_equations_100.py"),
        ("Like_Term_Equations_100_Problems", "Like-Term Equations · 괄호 유무별 100문항", PRACTICE + "like_terms_equations_100.py"),
    ],
    "5.1–5.2 · 소수와 백분율": [
        ("5.1_5.2_Grid_Connected_Bracket_Workbook", "Decimal Long Division · 모눈과 괄호 연결 개정본", PRACTICE + "5_1_5_2_detailed_20pages.py"),
        ("5.2_Benchmark_Percentages_100_Problems", "Benchmark Percentages · 10%, 5%, 2% 100문항", PRACTICE + "5_2_benchmark_100.py"),
        ("Percent_Integer_200_Problems", "Percent Conversions & Signed Integers · 200문항", PRACTICE + "percent_integer_200.py"),
    ],
    "5.1–5.2 · 세로셈 이전 판본": [
        ("5.1_5.2_Detailed_20Page_Workbook", "Decimal Long Division · 상세 교재 첫판", ""),
        ("5.1_5.2_Detailed_20Page_Large_Grid_Workbook", "Decimal Long Division · 넓은 모눈판", ""),
        ("5.1_5.2_Detailed_20Page_LaTeX_Long_Division_Workbook", "Decimal Long Division · LaTeX 모눈판", ""),
        ("5.1_5.2_Standard_Long_Division_Workbook", "Decimal Long Division · 표준형", ""),
        ("5.1_5.2_Clean_LaTeX_Long_Division_Workbook", "Decimal Long Division · LaTeX 정리판", ""),
    ],
}


def main():
    files = []
    for group, entries in GROUPS.items():
        for name, title, builder in entries:
            folder = "downloads" if name.startswith(("Volume_1", "Sunnys_Math_")) else "archive/pdf"
            filename = name if name.startswith("Sunnys_Math_") else PREFIX + name
            path = ROOT / folder / (filename + ".pdf")
            if builder:
                assert (ROOT / builder).is_file(), builder
            with fitz.open(path) as pdf:
                pages = len(pdf)
            files.append({
                "title": title, "group": group, "path": path.relative_to(ROOT).as_posix(),
                "pages": pages, "bytes": path.stat().st_size, "sha256": sha256(path.read_bytes()).hexdigest(),
                "builder": builder or None, "status": "생성 코드 제공" if builder else "PDF 보관본",
            })
    actual = {path.relative_to(ROOT).as_posix() for folder in ("downloads", "archive/pdf")
              for path in (ROOT / folder).glob("*.pdf")}
    assert actual == {file["path"] for file in files}
    curriculum = json.loads((ARCHIVE / "curriculum.json").read_text(encoding="utf-8"))
    units = curriculum["units"]
    assert sum(len(unit["lessons"]) for unit in units) == 30
    for unit in units:
        for lesson in unit["lessons"]:
            lesson["url"] = curriculum["courses"][lesson["course"]]
    dump = lambda data: json.dumps(data, ensure_ascii=False, indent=2)
    (ARCHIVE / "manifest.json").write_text(dump({"files": files}) + "\n", encoding="utf-8")
    (ARCHIVE / "catalog.js").write_text(
        "const worksheetCatalog = " + dump(files) + ";\n"
        "const curriculumUnits = " + dump(units) + ";\n", encoding="utf-8",
    )
    print(f"{len(files)} PDFs, 30 curriculum lessons")


if __name__ == "__main__":
    main()
