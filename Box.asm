// Box.asm - draw a black box while any key is pressed (Roll-number K = 69)
//
// Box position : row K = 69       -> first word address = SCREEN + 32*69 = 18592
// Box height   : 20 rows
// Box width    : 16 * ((69 mod 4) + 1) = 32 pixels = 2 words
//
// One screen row = 32 words, so the next row of the box is 32 addresses later.

(LOOP)
    @KBD
    D=M
    @PRESSED
    D;JNE           // key pressed -> go paint black
    @color
    M=0             // no key -> color = white (0)
    @DRAW
    0;JMP
(PRESSED)
    @color
    M=-1            // key -> color = black (-1 = 16 ones)

(DRAW)
    @18592          // SCREEN + 32*69
    D=A
    @addr
    M=D             // addr = start of first box row
    @20
    D=A
    @rows
    M=D             // rows = 20

(ROWLOOP)
    @color
    D=M
    @addr
    A=M
    M=D             // first word  (pixels 0-15)
    A=A+1
    M=D             // second word (pixels 16-31)

    @32
    D=A
    @addr
    M=D+M           // addr += 32 (next row)

    @rows
    M=M-1
    D=M
    @ROWLOOP
    D;JGT           // repeat until 20 rows done

    @LOOP
    0;JMP           // check keyboard again, forever
