import os

LINE = "One more story, please—Daddy said ask Mama, Mama said ask Daddy, nobody said no, so that's a yes!"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
