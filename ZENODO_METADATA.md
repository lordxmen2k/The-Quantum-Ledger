Description
-----------

In October 2026 Quantinuum published a paper with a trapped-ion
processor and a triangular colour code attached to it, claiming
below-threshold error correction at code distance seven: a logical error
rate of 5 × 10^-6 per syndrome-extraction round, a suppression factor of
twelve for every doubling of the distance, and a physical cost of 73
qubits for one logical qubit. Four months earlier Google Quantum AI had
published a distance-seven surface code on 101 superconducting qubits,
with a logical error rate of 0.143% per cycle of error correction and a
suppression factor of 2.14.

The comparison ran everywhere. **The two numbers do not measure the same
thing**, and the difference is not in the machines but in the units: one
is a per-round memory error on a trapped-ion processor, the other a
per-cycle error on a superconducting one, and the gap between them was
reported as a hundredfold advantage that the papers do not support.

**The denominator is the point.** A logical qubit is not a thing on the
chip; it is a claim about a collection of physical qubits, and every
such claim carries a bill — how many physical qubits it consumed, at
what code distance, with which decoder, measured with which
normalisation. Nobody prints the bill. This book prints both halves of
the account and does the arithmetic.

The book reads the papers. It reads the Quantinuum paper and the Google
paper in the original, takes their tables, their normalisation
conventions and their fitted suppression factors from the papers
themselves, and then does the overhead arithmetic the papers leave to
the reader. It separates ten measures that the field's vocabulary runs
together — per-round memory error, per-gate logical error, suppression
factor, encoding rate, break-even ratio, logical-qubit count, error
budget, cycle time, decoder latency and physical-qubit cost — and reports
what each is normalised by and what it can legitimately be compared with.

**The finding.** From the Quantinuum paper's own fitted law, a 10^-21
per-operation budget requires distance 37, and the colour code's exact
cost law — (3d²−1)/2 physical qubits per logical qubit, which reproduces
the paper's own counts of 13, 37 and 73 — puts that logical qubit at
**2,053 physical qubits**, against a published record of 73. On Google's
surface-code route the same budget requires distance 117 and **27,377
physical qubits**. The ratio of about thirteen comes from the suppression
factors, twelve against 2.14, and not from the error rates the press
compared. Across the Quantinuum paper's own four decoders the distance
moves from 37 to 45 and the cost from 2,053 to 3,037, and that spread is
reported rather than hidden.

The book also reports the apparatus, which is more carefully labelled
than the headlines suggest: the normalisation of the headline figure,
the shot counts, the confidence intervals, the four fitted suppression
factors, the cost law, the leakage contribution to the error budget, and
the corrected figure. **Google's record-setting surface-code paper
carried a mislabelled figure for sixteen months** — a repetition-code
panel captioned as a surface-code result — and it was corrected only on
28 April 2026.

The book also reports the field the records stand in. Between April and
November 2026 the overhead was attacked from three sides at once:
high-rate quantum low-density parity-check codes with rates above one
half and logical error rates near 10^-13 per round on reconfigurable atom
arrays; neural decoders that cut error rates by up to seventeenfold
while running thousands of times faster, funded by a $12 million
Department of Energy award; and autonomous error correction with no
measurement, no feedback and no ancilla overhead, in which a designed
dissipation removes the error instead of a decoder correcting it. The
Riverlane and Nature Research Intelligence Quantum Error Correction
Report of 25 November 2026 counts 1,156 surface-code papers against a
127% rise in qLDPC work. DARPA's own Quantum Benchmarking Initiative
lists six organisations in its final stage, not one of which had
published a below-threshold logical result when Quantinuum, which had,
was a stage behind.

The physics is explained from first principles: the three-qubit code
and the syndrome, stabilisers and what the distance means, the threshold
theorem stated carefully with its three noise models — 10.30% under
code-capacity assumptions, 2.90% under phenomenological ones, and
between 0.502% and 1.140% under circuit-level noise — and the much
smaller rigorous bounds. Then the cost laws by family, the
distance-scaling law and the six assumptions it makes, the error budget
of an algorithm and why a billion-gate algorithm tolerates 10^-21 per
operation while a shallower one does not, the conversion from a
per-round error to a per-operation error that no abstract states, the
decoder and the space-time graph it works on, and the correlated-error
floor that caps the distance. A reader with a mathematics background can
follow the argument and see exactly where the extrapolation stops.

**Attribution.** The results examined here are the work of Ali
Lavasani, Adam Reed, Joan Dreiling and twenty colleagues at Quantinuum,
and of Google Quantum AI and its collaborators; the threshold results
are Fowler, Mariantoni, Martinis and Cleland's, and the rigorous bounds
are Dennis, Kitaev, Landahl and Preskill's. This book reads that
literature, does the arithmetic from its own numbers, and reports what it
establishes and what it does not.

Subject headings
---------------

Quantum error correction; Fault-tolerant quantum computing; Logical
qubits; Surface codes; Colour codes; Quantum low-density parity-check
codes; Bosonic codes; Threshold theorem; Code distance; Quantum
computing -- industrial; Quantum processors; Quantum computing -- United
States -- Agencies and bureaus.

Keywords
--------

Generic (10): quantum computing; quantum error correction; fault tolerance;
quantum computing book; quantum technology; quantum information; error
correction; research monograph; quantum computing hardware; quantum computing
roadmap.

Specific (10): logical qubit; code distance; suppression factor; surface code;
colour code; qLDPC code; bosonic code; threshold theorem; encoding rate;
physical qubit overhead.

Notes
-----

Facts current as of 29 November 2026, 13:55 UTC. The 2026 results reported in
Part II -- the Quantinuum colour-code result of 16 October 2026, Google's
surface-code result of 9 December 2024 and its 28 April 2026 correction, the
high-rate qLDPC codes, the autonomous error-correction results and the DARPA
Quantum Benchmarking Initiative stage lists -- are cited from the journal
papers, the preprints and the agency's own pages, and are dated at the point
of use.

DOI status, checked 29 November 2026. 10.5281/zenodo.24659436 was reserved but
the record was not yet published, so doi.org returned 404 at the time of
checking; the number is the one printed in the book's cover, copyright page
and colophon, and the record must be published for it to resolve. The two
companion titles, 10.5281/zenodo.24635047 (Nobody Has Checked) and
10.5281/zenodo.24642653 (Two Motions of One Electron), are in the same
position. The first of the three is already live.

Source code, the research ledger and the build notes are published at
github.com/lordxmen2k/The-Quantum-Ledger.

This book is published under the Apache License, Version 2.0. The complete
licence text is available at apache.org/licenses/LICENSE-2.0.
