import os

LINE = (
    "Your resume was fine; we hired the hiring manager's nephew and "
    "needed a sentence that sounded like a process."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
