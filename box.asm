// Box for K = 48: rows 48 to 67, 1 word (16 pixels) wide, left edge
// First word of the box: SCREEN + 32*48 = 17920

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE
    @color
    M=0
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1

(DRAW)
    @17920
    D=A
    @addr
    M=D
    @20
    D=A
    @count
    M=D

(ROW)
    @color
    D=M
    @addr
    A=M
    M=D

    @32
    D=A
    @addr
    M=D+M

    @count
    MD=M-1
    @ROW
    D;JGT

    @LOOP
    0;JMP