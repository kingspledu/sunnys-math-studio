"""Run the archived ReportLab builders in a separate output directory."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys


RESOURCES = Path(__file__).resolve().parent
WORKSHEETS = RESOURCES / "worksheet-builders"
ROOT = RESOURCES.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "rebuild")
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    workspace = output / "builder-workspace"
    if workspace.exists():
        parser.error("Choose a fresh output directory. builder-workspace already exists.")
    serial = workspace / "volume-1"
    extra = workspace / "practice"
    serial.mkdir(parents=True)
    shutil.copytree(WORKSHEETS, extra, ignore=shutil.ignore_patterns("__pycache__"))
    for file in RESOURCES.glob("build_sunnys_math_volume1*.py"):
        shutil.copy2(file, serial)
    shutil.copy2(RESOURCES / "Sunnys_Learning_Math_Volume_1_Korean_Translation.json", serial)

    volume_builders = [
        serial / "build_sunnys_math_volume1.py",
        serial / "build_sunnys_math_volume1_twocol.py",
        serial / "build_sunnys_math_volume1_bilingual.py",
    ]
    for file in volume_builders + sorted(extra.glob("build_sunnys*.py")):
        subprocess.run([sys.executable, str(file)], cwd=file.parent, check=True)

    pdf_folder = output / "pdf"
    pdf_folder.mkdir(exist_ok=True)
    for folder in (serial / "output" / "pdf", serial, extra):
        for pdf in sorted(folder.glob("*.pdf")):
            shutil.copy2(pdf, pdf_folder / pdf.name)
    print(f"Rebuilt PDFs: {pdf_folder}")


if __name__ == "__main__":
    main()
