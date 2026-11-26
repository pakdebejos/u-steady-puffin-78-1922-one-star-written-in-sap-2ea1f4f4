"""One Star He Moved Me: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'One Star, Written in Sap' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 190 UTF-8 characters, inside the 1-279 gate.
"""
import os

LINE = "One star. He moved me to the 'bright spot' above the radiator, where my leaves crisped like toast, and when I dropped one in protest he called it seasonal shedding and bought a plastic fern."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
