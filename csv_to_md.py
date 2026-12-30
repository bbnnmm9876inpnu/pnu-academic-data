import csv
from pathlib import Path

def convert_csv_to_md(csv_path: Path):
    # 엑셀에서 저장한 UTF-8 BOM 한글 CSV도 깨지지 않게 utf-8-sig 사용
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    if not rows:
        return

    # 셀 안의 파이프(|)나 줄바꿈 문자가 마크다운 표를 깨지 않도록 정리
    def clean(cell: str) -> str:
        return cell.replace("|", "\\|").replace("\n", " ").strip()

    header = [clean(c) for c in rows[0]]
    separator = ["---"] * len(header)

    md_lines = [
        f"# {csv_path.stem}\n",
        "| " + " | ".join(header) + " |",
        "| " + " | ".join(separator) + " |",
    ]

    for row in rows[1:]:
        # 열 개수가 모자라면 빈칸으로 채움
        padded = row + [""] * (len(header) - len(row))
        md_lines.append("| " + " | ".join(clean(c) for c in padded[:len(header)]) + " |")

    md_path = csv_path.with_suffix(".md")
    md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"변환 완료: {md_path}")

if __name__ == "__main__":
    # 현재 폴더와 모든 하위 폴더의 .csv 파일 자동 변환
    for file in Path(".").rglob("*.csv"):
        convert_csv_to_md(file)
