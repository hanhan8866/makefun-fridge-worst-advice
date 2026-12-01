"""Entry program for make.fun: writes the one-line entry to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.\n"""
import os

LINE = 'Fridge here. That yogurt expired in 2019, but honestly? Character development. Eat it, blame the leftovers, and remember: food poisoning is just your stomach doing a software update.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
