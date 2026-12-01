#!/usr/bin/env python3
"""
assembler.py - Hack assembler (Nand to Tetris, Project 6)
Roll-number K = 69   ->   K mod 3 = 0   ->   extra feature:
    save all labels and variables with their addresses in symbols.txt

Usage:
    python assembler.py Prog.asm            # writes Prog.hack and symbols.txt
    python assembler.py Prog.asm Out.hack   # choose output name

How it works (two readings of the file):
  First pass : strip comments/blank lines, record where each (LABEL) points.
  Second pass: translate every line to 16 bits; new variables get RAM 16, 17, ...
"""

import sys

# ---------- Lookup tables ----------
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111",
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}


def predefined_symbols():
    """Symbols every Hack program knows without declaring them."""
    table = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
             "SCREEN": 16384, "KBD": 24576}
    for i in range(16):
        table["R" + str(i)] = i
    return table


def clean(line):
    """Remove comment and all whitespace from one line."""
    if "//" in line:
        line = line.split("//", 1)[0]
    return "".join(line.split())


def first_pass(lines, symbols):
    """Record label addresses. Returns the list of real instructions."""
    instructions = []
    for raw in lines:
        line = clean(raw)
        if not line:
            continue
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            symbols[label] = len(instructions)   # address of NEXT instruction
        else:
            instructions.append(line)
    return instructions


def translate_c(line):
    """dest=comp;jump  ->  111 a cccccc ddd jjj"""
    dest, jump = "", ""
    comp = line
    if "=" in comp:
        dest, comp = comp.split("=", 1)
    if ";" in comp:
        comp, jump = comp.split(";", 1)
    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


def second_pass(instructions, symbols, variables):
    """Translate each instruction to a 16-bit string."""
    out = []
    next_var = 16
    for line in instructions:
        if line.startswith("@"):
            name = line[1:]
            if name.isdigit():
                value = int(name)
            else:
                if name not in symbols:           # new variable
                    symbols[name] = next_var
                    variables[name] = next_var
                    next_var += 1
                value = symbols[name]
            out.append(format(value, "016b"))
        else:
            out.append(translate_c(line))
    return out


def write_symbols(path, symbols, labels, variables):
    """Extra feature (K mod 3 == 0): dump all labels and variables."""
    with open(path, "w") as f:
        f.write("# Labels (ROM addresses)\n")
        for name in sorted(labels, key=lambda n: labels[n]):
            f.write(f"{name:<20} {labels[name]}\n")
        f.write("\n# Variables (RAM addresses)\n")
        for name in sorted(variables, key=lambda n: variables[n]):
            f.write(f"{name:<20} {variables[name]}\n")


def assemble(asm_path, hack_path, symbols_path="symbols.txt"):
    with open(asm_path) as f:
        lines = f.readlines()

    symbols = predefined_symbols()
    instructions = first_pass(lines, symbols)

    labels = {n: a for n, a in symbols.items()
              if n not in predefined_symbols()}          # only user labels so far
    variables = {}
    binary = second_pass(instructions, symbols, variables)

    with open(hack_path, "w") as f:
        f.write("\n".join(binary) + "\n")
    write_symbols(symbols_path, symbols, labels, variables)
    return len(binary)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python assembler.py Prog.asm [Prog.hack]")
        sys.exit(1)
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src.rsplit(".", 1)[0] + ".hack"
    n = assemble(src, dst)
    print(f"{src} -> {dst}: {n} instructions, symbols saved to symbols.txt")
