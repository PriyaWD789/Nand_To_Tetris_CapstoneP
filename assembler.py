import sys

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

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED["R" + str(i)] = i


def clean(line):
    line = line.split("//")[0]
    return "".join(line.split())


def dest_bits(dest):
    a = "1" if "A" in dest else "0"
    d = "1" if "D" in dest else "0"
    m = "1" if "M" in dest else "0"
    return a + d + m


def first_pass(lines, symbols, user_defined):
    instructions = []
    for line in lines:
        line = clean(line)
        if line == "":
            continue
        if line.startswith("("):
            label = line[1:-1]
            symbols[label] = len(instructions)
            user_defined.append(label)
        else:
            instructions.append(line)
    return instructions


def translate_a(line, symbols, user_defined, next_address):
    name = line[1:]
    if name.isdigit():
        return format(int(name), "016b"), next_address
    if name not in symbols:
        symbols[name] = next_address
        user_defined.append(name)
        next_address += 1
    return format(symbols[name], "016b"), next_address


def translate_c(line):
    dest = ""
    jump = ""
    if "=" in line:
        dest, line = line.split("=")
    if ";" in line:
        line, jump = line.split(";")
    return "111" + COMP[line] + dest_bits(dest) + JUMP[jump]


def second_pass(instructions, symbols, user_defined):
    output = []
    next_address = 16
    for line in instructions:
        if line.startswith("@"):
            code, next_address = translate_a(line, symbols, user_defined, next_address)
        else:
            code = translate_c(line)
        output.append(code)
    return output


def write_symbols(symbols, user_defined, path):
    with open(path, "w") as f:
        for name in user_defined:
            f.write(name + " " + str(symbols[name]) + "\n")


def main():
    asm_path = sys.argv[1]
    hack_path = asm_path.rsplit(".", 1)[0] + ".hack"
    symbols_path = "symbols.txt"

    with open(asm_path) as f:
        lines = f.readlines()

    symbols = dict(PREDEFINED)
    user_defined = []

    instructions = first_pass(lines, symbols, user_defined)
    output = second_pass(instructions, symbols, user_defined)

    with open(hack_path, "w") as f:
        f.write("\n".join(output) + "\n")

    write_symbols(symbols, user_defined, symbols_path)
    print("Wrote " + hack_path + " and " + symbols_path)


main()