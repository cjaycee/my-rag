from pathlib import Path

docs_folder = Path("docs")

for file in sorted(docs_folder.glob("*.txt")):
    text = file.read_text(encoding="utf-8")
    print(file.name, len(text), "characters")