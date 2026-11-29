# Zenodo submission — *The Quantum Ledger*

Everything below is the form data for the Zenodo record. Copy it into
the "New version" form at `zenodo.org/doi/10.5281/zenodo.24659436`, or
upload the PDF with `--doi 10.5281/zenodo.24659436` on the command line.

## DOI status, checked 29 November 2026

| DOI | Status |
|---|---|
| `10.5281/zenodo.24659436` (this book) | **not yet live** — `doi.org` returns 404 and DataCite holds no metadata. The number is reserved and correct; the record has to be published for it to resolve. |
| `10.5281/zenodo.24642653` (Two Motions of One Electron) | **not yet live** — same. |
| `10.5281/zenodo.24635047` (Nobody Has Checked) | **live** — resolves to the published record, confirmed in DataCite as *"Nobody Has Checked: A Critical Audit of the Closest Attempt at P vs NP — Circuit Lower Bounds, the Exponential Time Hypothesis, and the Gap That Remains"*, publication year 2026. |

A 404 from `doi.org` for a reserved Zenodo DOI is normal until the
record is published; the DOI number itself is not in question.

---

## Upload

* **File:** `output/The-Quantum-Ledger.pdf` (9.3 MB, 186 pages)
* **Optional also upload:** `figures/cover_front.png`,
  `figures/cover_back.png` (300 DPI cover plates), and
  `research/build_notes.md`
* **Reserve DOI:** `10.5281/zenodo.24659436`

## Metadata

**Title**
```
The Quantum Ledger: What Fault Tolerance Actually Costs
```

**Creators**
```
Mc Kenzie, Gerald Enrique Nelson
```

**Description**
```
Two companies announced in 2026 that they had built a quantum computer
that corrects its own errors. One produced the number 99.9995%, and the
comparison that followed was wrong -- not because either result was
false, but because the two numbers did not measure the same thing.

A logical qubit is a claim about a collection of physical qubits, and
every such claim carries a denominator: how many physical qubits it
consumed, at what code distance, with which decoder, measured with
which normalisation. This book takes the two 2026 records -- Quantinuum's
colour-code result of 16 October 2026 and Google's surface-code result
of 9 December 2024, with its April 2026 correction -- and the overhead
arithmetic, takes all three from the papers, and puts them on facing
pages.

From the Quantinuum paper's own fitted law, a 10^-21 per-operation
budget requires distance 37 and 2,053 physical qubits per logical qubit,
against a published record of 73. On Google's surface-code route the
same budget requires distance 117 and 27,377 physical qubits. The ratio
comes from the suppression factor -- twelve against 2.14 -- and not
from the error rates the press compared.

Twenty-eight chapters in five parts, with the mathematics developed from
first principles: the three-qubit code and the syndrome, stabilisers and
the meaning of the distance, the threshold theorem stated carefully with
its three noise models, the cost of a logical qubit by code family, the
distance-scaling law and what it assumes, the error budget of an
algorithm, the extrapolation and its caveats, the roadmaps priced, and
what remains open -- the decoder, the error model, the assumption
nobody has tested at scale, and an honest answer to the question
everybody asks.
```

**Publication type** `Book`
**Publisher** `Tico Internet LLC`
**Publication date** `2026-11-29`
**Version** `v1`
**Language** `eng`
**Rights** `Copyright (c) 2026 Gerald Enrique Nelson Mc Kenzie. All rights reserved.`

**Licence** `Apache License 2.0`
(Zenodo's licence list: "Apache License 2.0" — the book's own colophon
states Apache License 2.0, and the repository carries no copy of the
licence text, so the licence file should be uploaded with the record.)

**ISBN** `978-1-0000-0000-0` (placeholder — to be assigned on
publication; the copyright page says so)

## Subject headings

```
Quantum error correction
Fault-tolerant quantum computing
Logical qubits
Surface codes
Colour codes
Quantum low-density parity-check codes
Bosonic codes
Threshold theorem
Code distance
Quantum computing -- industrial
Quantum processors
Quantum computing -- United States -- Agencies and bureaus
```

## Keywords

Ten generic:
```
quantum computing
fault tolerance
quantum error correction
error correction
quantum information
quantum computing hardware
quantum technology
quantum processor
quantum codes
quantum computing roadmap
```

Ten specific:
```
logical qubit
code distance
suppression factor
surface code
colour code
qLDPC code
bosonic code
threshold theorem
encoding rate
physical qubit overhead
```

## Related identifiers

| Relation | Identifier |
|---|---|
| DOI | `10.5281/zenodo.24659436` |
| Related work | `10.5281/zenodo.24635047` — *Nobody Has Checked: A Critical Audit of the Closest Attempt at P vs NP* |
| Related work | `10.5281/zenodo.24642653` — *Two Motions of One Electron: Orbital Motion, Spin, and the Coupling That Built Spintronics* |
| Other | `https://github.com/lordxmen2k/The-Quantum-Ledger` — source repository: sources, build scripts, research ledger, figures and build notes |

## Notes for the record

* The three titles above are marketed as a set: the first audits a
  contested claim, the second applies the same discipline to undisputed
  physics, and this one applies it to a field's own headline numbers.
* The book's own currency date is 29 November 2026, 13:55 UTC, and every
  time-sensitive statement is dated where it appears.
* The source repository is published and the work is committed in
  semantic commits; each commit is revertible on its own.
