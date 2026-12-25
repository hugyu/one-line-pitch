import os

LINE = "You sleep. I ship. The bounty pays us both."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
