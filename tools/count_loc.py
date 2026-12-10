from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS = {".py", ".js", ".css", ".html"}
total = 0
for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix in EXTENSIONS and ".venv" not in path.parts:
        count = sum(1 for line in path.open(encoding="utf-8", errors="ignore") if line.strip())
        total += count
        print(f"{count:>8,}  {path.relative_to(ROOT)}")
print(f"TOTAL NON-BLANK SOURCE LINES: {total:,}")
