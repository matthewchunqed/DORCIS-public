import re

target_file = "impqiskit_1A4C6F392DB7508E_1.py"

# Toffoli: T-depth 1 on four clean ancillas (Selinger 2013).


def toffoli(a, b, c, n0, n1, n2, n3):
    L1 = [(a, n0), (b, n1)]
    L2 = [(a, n2), (b, n3), (c, n0)]
    L3 = [(b, a), (c, n1), (n0, n3)]
    out = ["circuit.h(%d)" % c]
    for layer in (L1, L2, L3):
        out += ["circuit.cx(%d,%d)" % xy for xy in layer]
    out += ["circuit.t(%d)" % q for q in (b, c, n2, n3)]
    out += ["circuit.tdg(%d)" % q for q in (a, n0, n1)]
    for layer in (L3, L2, L1):
        out += ["circuit.cx(%d,%d)" % xy for xy in layer]
    out.append("circuit.h(%d)" % c)
    return "\n".join(out)


with open(target_file) as f:
    text = f.read()
n = int(re.search(r"QuantumCircuit\((\d+)\)", text).group(1))
if "ccx" in text:
    text = text.replace("QuantumCircuit(%d)" % n, "QuantumCircuit(%d)" % (n + 4), 1)
    text = re.sub(r"circuit\.ccx\(\(?(\d+)\)?,\s*\(?(\d+)\)?,\s*\(?(\d+)\)?\)",
                  lambda m: toffoli(*map(int, m.groups()), n, n + 1, n + 2, n + 3), text)
    text = text.replace("#note that this is the non-decomposed depth", "", 1)

with open("decomposed_" + target_file, "w") as f:
    f.write(text)
