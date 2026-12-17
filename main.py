import os

LINE = "I am so sorry — I deleted production by mistake, but I have labeled the backup, made tea for the restore, and saved you the last biscuit; no rush at all, whenever you're ready."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
