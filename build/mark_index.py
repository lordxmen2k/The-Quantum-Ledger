#!/usr/bin/env python3
"""Insert index marks into the chapter sources.

One mark per term per chapter: the first occurrence of the term in each
chapter file gets an \\idx{entry} immediately after it, which is the house
convention (the mark prints nothing in the text and records the page).

Idempotent: a term already marked in a file is skipped.
"""
import re
import glob
import sys

# (index entry, regex)
TERMS = [
    ("Ajtai, Pal", r"\bAjtai\b"),
    ("Anderson, P. W.", r"\bAnderson\b"),
    ("Anomalous Zeeman effect", r"anomalous Zeeman effect"),
    ("Antiferromagnet, synthetic", r"synthetic antiferromagnet"),
    ("Berry curvature", r"Berry curvature"),
    ("Bloch band", r"Bloch band"),
    ("Bloch equations", r"Bloch equations"),
    ("Bloch sphere", r"Bloch sphere"),
    ("Bloch state", r"Bloch state"),
    ("Bloch vector", r"Bloch vector"),
    ("Bloch wall", r"Bloch wall"),
    ("Bloch, Felix", r"\bBloch\b"),
    ("Bohr magneton", r"Bohr magneton"),
    ("Bohr model", r"\bBohr(?:'s|')[^.]*?model|Bohr orbit|Bohr model"),
    ("Born rule", r"Born's rule|Born rule"),
    ("Charge current", r"charge current"),
    ("Charge noise", r"charge noise"),
    ("Clebsch--Gordan coefficients", r"Clebsch--Gordan"),
    ("Coherence time", r"coherence time"),
    ("Compton wavelength", r"Compton wavelength"),
    ("Configuration space", r"configuration space"),
    ("Continuity equation", r"continuity equation"),
    ("Darwin term", r"Darwin term"),
    ("Density matrix", r"density matrix|density operator"),
    ("Dirac equation", r"Dirac equation"),
    ("Dirac spinor", r"Dirac spinor"),
    ("Domain wall", r"domain wall"),
    ("Double cover", r"double cover"),
    ("Effective field", r"effective field"),
    ("Ehrenfest's theorem", r"Ehrenfest"),
    ("Electron anomaly", r"electron anomaly|anomalous magnetic moment"),
    ("Exchange interaction", r"exchange interaction|\bexchange\b"),
    ("Fano's theorem", r"Fano"),
    ("Fine structure", r"fine structure"),
    ("Fine-structure constant", r"fine-structure constant"),
    ("Fock, Dirac spinor", r"Dirac spinor"),
    ("Group velocity", r"group velocity"),
    ("Half-angle rule", r"half-angle rule|half-angle"),
    ("Heavy elements", r"heavy elements|heavy atoms"),
    ("Hole theory", r"hole theory"),
    ("Hyperfine structure", r"hyperfine structure"),
    ("Isotopic purification", r"isotopically|isotopic"),
    ("Lamb shift", r"Lamb shift"),
    ("Larmor frequency", r"Larmor frequency"),
    ("Larmor theorem", r"Larmor"),
    ("Majorana", r"\bMajorana\b"),
    ("Magnetic moment", r"magnetic moment"),
    ("Magnetisation", r"magnetisation"),
    ("Mixing state", r"mixed state|mixing state"),
    ("Neutron", r"\bneutron\b"),
    ("Nuclear induction", r"nuclear induction"),
    ("Nuclear spin", r"nuclear spin"),
    ("Orbital angular momentum", r"orbital angular momentum"),
    ("Orbital Hall effect", r"orbital Hall effect"),
    ("Orbital torque", r"orbital torque"),
    ("Pauli equation", r"Pauli equation"),
    ("Pauli matrices", r"Pauli matrices"),
    ("Pauli principle", r"Pauli exclusion|exclusion principle"),
    ("Probability current", r"probability current"),
    ("Pure state", r"pure state"),
    ("Purcell, E. M.", r"\bPurcell\b"),
    ("Quantum force", r"quantum force"),
    ("Quantum number", r"quantum number"),
    ("Rabi frequency", r"Rabi frequency"),
    ("Rabi oscillations", r"Rabi oscillation"),
    ("Relativization", r"relativiz"),
    ("Rotating frame", r"rotating frame"),
    ("Schrödinger equation", r"Schr[öo]dinger equation"),
    ("Schrödinger, Erwin", r"\bSchr[öo]dinger\b"),
    ("Silicon, spin qubit in", r"silicon spin|silicon-spin|silicon quantum"),
    ("Sommerfeld", r"Sommerfeld"),
    ("Spin", r"\bspin\b"),
    ("Spin--orbit torque", r"spin--orbit torque|spin-orbit torque|SOT"),
    ("Spherical harmonics", r"spherical harmonic"),
    ("Stern--Gerlach experiment", r"Stern--Gerlach|Stern and Gerlach"),
    ("Superposition", r"superposition"),
    ("Thomas precession", r"Thomas precession|Thomas-precession|Thomas'"),
    ("Two-adic valuation", r"two-adic"),
    ("Valley splitting", r"valley splitting"),
    ("Valley, of a semiconductor", r"\bvalley\b"),
    ("Zeeman effect", r"Zeeman effect"),
    ("Zeeman, Pieter", r"\bZeeman\b"),
]

SKIP = re.compile(r"\\(code|texttt|path|label|ref|cite|idx)\{")
HEADING = re.compile(r"\\(?:sub)*section\{|\\chapter\{|\\caption\{|\\title\{")


def mark_file(path):
    src = open(path, encoding="utf-8").read()
    out = src
    added = 0
    for entry, pattern in TERMS:
        if ("\\idx{%s}" % entry) in out:
            continue
        rx = re.compile(pattern)
        pos = 0
        while True:
            m = rx.search(out, pos)
            if not m:
                break
            line_start = out.rfind("\n", 0, m.start()) + 1
            if HEADING.search(out[line_start:m.start()]):
                pos = m.end()
                continue
            prefix = out[max(0, m.start() - 40):m.start()]
            if SKIP.search(prefix) and not prefix.rstrip().endswith("\\"):
                pos = m.end()
                continue
            out = out[:m.end()] + "\\idx{%s}" % entry + out[m.end():]
            added += 1
            pos = m.end() + len("\\idx{%s}" % entry)
            break
    if added:
        open(path, "w", encoding="utf-8").write(out)
    return added


def main():
    dry = "--dry" in sys.argv
    total = 0
    for path in sorted(glob.glob("source/chapters/ch*.tex")):
        if dry:
            src = open(path, encoding="utf-8").read()
            n = sum(1 for e, _ in TERMS if "\\idx{%s}" % e not in src)
        else:
            n = mark_file(path)
        if n:
            print("%-30s %3d marks" % (path, n))
        total += n
    print("total marks:", total)


if __name__ == "__main__":
    main()
