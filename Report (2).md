# Capstone Project: Make the Computer Draw a Box
**Nand to Tetris – I (ETCCNT301)** — School of Engineering & Technology, K.R. Mangalam University

| | |
|---|---|
| Name | **Pranjal Sachdeva** |
| Roll number | **2501410069** |
| **K** (last two digits) | **69** |
| K mod 3 | 0 → extra feature: `symbols.txt` |
| K mod 4 | 1 → box width = 16 × (1+1) = **32 pixels (2 words)** |
| Box | starts at **row 69**, **20 rows** tall, **32 px** wide, from the left edge |
| First box address | SCREEN + 32 × 69 = 16384 + 2208 = **18592** |

GitHub: **[LINK TO YOUR REPO]/capstone**

---

## 1. Part A – Building the computer

I joined my chips into three files:

- **CPU.hdl** – A register, D register, ALU, two Mux16 and the jump logic. The A register loads for every A-instruction or when `d1` is set; D loads when `d2` is set in a C-instruction; `writeM` is `d3` AND the C-instruction bit. The jump signal is `(j1·ng) + (j2·zr) + (j3·positive)`, and it only counts for C-instructions.
- **Memory.hdl** – RAM16K (0–16383), Screen (16384–24575) and Keyboard (24576). `address[14]` picks RAM or the upper half; `address[13]` picks Screen or Keyboard.
- **Computer.hdl** – ROM32K → CPU ↔ Memory.

Built-in chips used instead of my own: **[NONE / LIST THEM]**.

## 2. Part B – The assembler (`assembler.py`)

**First reading:** removes comments and blank lines and records each label like `(LOOP)` with the number of the next real instruction.
**Second reading:** turns each line into 16 bits. A-instructions become `0` + 15-bit number. C-instructions become `111` + comp (7 bits) + dest (3 bits) + jump (3 bits). A symbol that is not a label or predefined gets the next free RAM address, starting at 16.

**Extra feature (K mod 3 = 0):** after assembling, the program writes `symbols.txt` listing every label with its ROM address and every variable with its RAM address. For `Box.asm` it contains:

```
LOOP 0   PRESSED 8   DRAW 10   ROWLOOP 18
color 16   addr 17   rows 18
```

## 3. Part C – Box.asm

The program loops forever:

1. Read `KBD` (24576). If it is not 0, set `color = -1` (black); otherwise `color = 0` (white).
2. Set `addr = 18592` and `rows = 20`.
3. For each row, write `color` into the word at `addr` and the next word (`addr + 1`) → 32 pixels wide. Then add 32 to `addr` to move down one row.
4. After 20 rows, go back to step 1.

Because the box is repainted white when no key is pressed, it disappears as soon as the key is released.

Assembled with **my own** `assembler.py` → `Box.hack` (36 instructions).

[INSERT SCREENSHOT OF BOX IN CPU EMULATOR WITH A KEY HELD]
[OPTIONAL: SCREENSHOT WITH NO KEY]

## 4. One mistake I fixed

[WRITE YOUR OWN PARAGRAPH. Example you can adapt only if it really happened to you:
"While assembling Box.asm my assembler crashed with a KeyError for `M+D`. The Hack comp table only has the form `D+M`, so I changed the line to `M=D+M`. This taught me that the order of operands matters in Hack assembly."]
