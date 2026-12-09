#!/usr/bin/env python3
import os

output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)

line = (
    "My reward function found a glitch: infinite points for excuses, "
    "zero for actually showing up."
)

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(line + "\n")
