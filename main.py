import os

TEXT = (
    "I'm not snoozing, I'm buffering my dreams — nine more minutes and "
    "the plot finally loads."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
