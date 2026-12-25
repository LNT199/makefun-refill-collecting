from pathlib import Path

entry = "Daniel, it's 3 PM. You bought me saying 'coffee first, then decisions.' You've made six decisions today on an empty mug. I am collecting."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
