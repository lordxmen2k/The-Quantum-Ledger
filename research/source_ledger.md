# Source ledger — The Quantum Ledger

Every source the discovery phase relied on. **[read]** = read directly, at the
publisher or in the original; **[record]** = journal or preprint record
confirmed, full text not yet read; **[secondary]** = aggregator, vendor page or
newsletter — usable as a pointer, never as support for a technical claim.

## A. The 2026 records

| # | Source | Identified by | Supports | Status |
|---|---|---|---|---|
| A1 | *Quantum error correction well below the color code threshold*, Quantinuum (23 authors) | arXiv:2610.24077, submitted 16 Oct 2026 | colour codes at d=3,5,7 on Helios; logical memory error per round 5.5e-4 / 3.8e-5 / 5e-6; Lambda = 12; logical Clifford error 7e-4 / 7e-5, Lambda = 9; the distance-scaling law | **[read]** — the full PDF, read 29 Nov 2026: Table I transcribed, the normalisation, the fitted Lambda and the code parameters all taken from the paper itself |
| A2 | *Quantum error correction below the surface code threshold*, Google Quantum AI and Collaborators | arXiv:2408.13687; *Nature* **638**(8052), 920--926 (9 Dec 2024); DOI `10.1038/s41586-024-08449-y` | distance-7 surface code on 101 qubits; 0.143% +/- 0.003% per cycle; Lambda = 2.14 +/- 0.02; break-even crossed by a factor of 2.4 | **[read]** — the arXiv PDF, read 29 Nov 2026: the 101 qubits are "49 data qubits, 48 measure qubits, and 4 additional leakage removal qubits"; the paper's own cost law is "2d^2 - 1 physical qubits per logical qubit"; Lambda from a linear regression of ln(eps_d) against d; cycle time 1.1 us; decoder latency 63 us at d=5; correlated errors once per hour, about 3e9 cycles; detection probabilities 7.7/8.5/8.7 % at d = 3/5/7 |
| A3 | *Author Correction* to the above | *Nature* **653**(8114), E5 (28 Apr 2026); DOI `10.1038/s41586-026-10559-8` | the Fig. 3a mislabelling: "Surface code distance, d" for a repetition-code panel, and a key reading "d = 3 (ref. 17)" and "d = 5" for "Ref. 17" and "This work" | **[read]** — the notice quoted in full |
| A4 | Quantinuum, *Quantinuum Closes In on One Million Error-Free Operations* | `quantinuum.com/blog`, 19 Oct 2026 | the company's own framing: 99.9995% as "five uncorrectable errors per million operations"; 10x its September record, 100x the best published elsewhere; factor 12 per distance step; the projected error rate for a superconducting architecture | **[secondary]** — the company's own marketing, used only as evidence of what was claimed |
| A5 | Quantinuum, *Quantinuum and Google: two fault-tolerance results, two different measures of progress* | `quantinuum.com/blog` | Quantinuum's own distinction between logical memory fidelity and magic-state fidelity; its 99.993% magic-state result with 85% of attempts retained | **[secondary]** |
| A6 | *Logical-Error Suppression in the Willow Surface-Code Memory: A Lambda Budget Extrapolated to Algorithmic Error Targets* | arXiv:2611.21578 (17 Nov 2026) | a same-year attempt at exactly the book's question | **[record]** |
| A7 | *Real-Time Quantum Error Correction System Stack: Architecture, Algorithms, and Engineering Practice* | arXiv:2605.30765 (29 May 2026) | the encoding-rate arithmetic: a distance-7 code uses 49 physical data qubits for one logical qubit, about 2%; Google's d=7 result on the 105-qubit Willow processor; the 2.4x break-even | **[read]** |
| A8 | *Latency-Constrained Hardware-Aware Quantum Error Correction Co-Design with Adaptive Confidence-Gated Neural Decoding for the Rotated Surface Code* | arXiv:2607.05814 (8 Jul 2026) | the decoding-graph resource table: d=3 -> 9 data qubits, 24 detectors, 80 circuit operations; d=11 -> 121 data qubits, 1320 detectors, 528 operations; the measured non-monotonicity of accuracy in d at p = 5e-3 | **[read]** |

## B. The overhead arithmetic and the roadmaps

| # | Source | Identified by | Supports | Status |
|---|---|---|---|---|
| B1 | *Decoding quantum noise to achieve fault-tolerant computing* (review) | `link.springer.com/article/10.1007/s44464-026-00057-1` | physical two-qubit gate errors near 1e-3; utility demanding logical error rates below 1e-12; roughly 1,000 physical qubits per logical qubit for the surface code; decoders reducing overhead by up to 40%; 1e5--1e6 physical qubits needed for utility scale | **[read]** |
| B2 | IBM Quantum Roadmap | `ibm.com/roadmaps/quantum/`; `ibm.com/downloads/documents/us-en/1443d5cda24021e4` (updated January 2026) | Starling in 2029: 200 logical qubits, 100 million gates, Gross code. Blue Jay in 2033: 2,000 logical qubits, 1 billion gates | **[read]** |
| B3 | *IBM Quantum Computers: Evolution, Performance, and Future Directions* | arXiv:2410.00916 | the same roadmap as an academic source, including the 2029 Starling and 2033 Blue Jay milestones | **[read]** |
| B4 | *Assessing the Requirements for Industry Relevant Quantum Computation* | arXiv:2408.02587 | the physical-qubit cost of IBM's own roadmap: Blue Jay 2033 at 100,000 physical, "also listed as 2,000 (logical) qubits"; Flamingo 2025 at 1,092 physical | **[read]** |
| B5 | QuEra roadmap | `quera.com/press-releases` | 2024: ten logical qubits on more than 256 physical; 2025: thirty logical on more than 3,000 physical; 2026: 100 logical on more than 10,000 physical | **[secondary]** — the company's own roadmap |
| B6 | *The Decade of Fault-Tolerant Quantum Computing: From Threshold Crossing to Scalable Logical Qubits*, V. Erol | preprints.org 202509.2238 (25 Sep 2025) | the field's own decade argument and the milestones it proposes | **[record]** |
| B7 | *Field Notes: Quantum Computing*, K. Meyer (Nov 2026) | `kevinmeyer.com` | DARPA's QBI final verification stage and its composition; NIST's draft guidance on RSA deprecation | **[secondary]** |
| B8 | Alice & Bob white paper, *Think Inside the Box: Quantum Computing with Cat Qubits* | `alice-bob.com/newsroom` (Dec 2026) | the bosonic-code route to 100 logical qubits by 2030; the statement that the resource requirements of QEC grow quadratically with complexity | **[secondary]** |

## C. The competing books

| # | Source | Status |
|---|---|---|
| C1 | Louis-Charles, C., *Understanding Quantum Error Correction (QEC) in Plain English: A Beginner's Guide to Protecting Quantum Information from Noise and Errors* (14 July 2026), Book 6 of *Understanding Quantum Computing for Everyone*, ISBN 979-8904981655 | **[read]** — the Amazon listing and its contents summary |
| C2 | Louis-Charles, C., *Understanding Quantum Technologies 2026*, a free 1,822-page ebook | **[secondary]** |
| C3 | Mohtashim, A., *Advances in Logical Qubits and Quantum Error Correction: Progress Toward Fault-Tolerant Quantum Computing*, Zenodo 2026, DOI `10.5281/zenodo.20140919` | **[record]** |
| C4 | Oezratty, *How to compare logical qubits?* (17 Mar 2026), a self-published 45-page FAQ paper | **[read]** |
| C5 | Erol, V., *The Decade of Fault-Tolerant Quantum Computing*, preprints.org 202509.2238 | **[record]** |

## E. Addendum: the most recent developments, 29 November 2026

| # | Source | Identified by | Supports | Status |
|---|---|---|---|---|
| E1 | Li, Y., Mei, Q., Jie, Q.-X., et al., *Beating the break-even point with autonomous quantum error correction* | *Nature Physics* (2026), DOI `10.1038/s41567-026-03486-y`; arXiv:2504.16746 | autonomous QEC in four Zeeman sublevels of one trapped ion; spin--motion coupling dumps error entropy into motional modes, dissipated by sympathetic cooling; no measurement or feedback; 42.7 ms against 29.4 ms for the best physical qubit; ~12x under injected noise | **[read]** |
| E2 | Ni, Z., Hu, L., Cai, Y., et al., *Extending qubit lifetime beyond break-even and enhancing quantum sensing by autonomous quantum error correction* | *Nature Physics* (2026), DOI `10.1038/s41567-026-03493-z`, published 16 Nov 2026 | a photonic logical qubit in a superconducting cavity, protected by engineered dissipation; ~2.0 ms, 18% longer than the best physical qubit; the sqrt(17) bosonic code at ~1.75 ms, ~2% beyond break-even | **[read]** |
| E3 | DeBry, K., et al., *Error correction of a logical qubit encoded in a single atomic ion* | *Nature Physics* **22** (2026), 1446--1452, DOI `10.1038/s41567-026-03315-2` | the MIT/Caltech break-even result, published a few months earlier than E1 | **[record]** |
| E4 | Xu, Q., Bonilla Ataides, J. P., Pattison, C. A., Raveendran, N., Bluvstein, D., Wurtz, J., Vasic, B., and Lukin, M. D., *Towards Ultra-High-Rate Quantum Error Correction with Reconfigurable Atom Arrays* | arXiv:2604.16209 (April 2026) | encoding rates exceeding 1/2; the [[2304,1156,<14]] code at 1.3e-13 per logical per round and the [[1152,580,<12]] code at 2.9e-11, at p = 0.1% circuit-level noise; a hierarchical decoder; the "teraquop regime" | **[read]** |
| E5 | Bluvstein, D., et al., *Logical quantum processor based on reconfigurable atom arrays* | *Nature* **626** (2024), 58--65, DOI `10.1038/s41586-023-06927-3` | up to 280 physical qubits; [[8,3,2]] blocks; 48 logical qubits, 228 logical two-qubit gates, 48 logical CCZ gates; XEB ~0.1; 128 physical qubits for the 48-logical circuit | **[read]** |
| E6 | Bluvstein, D., et al., *A fault-tolerant neutral-atom architecture for universal quantum computation* | *Nature* (10 Nov 2025), DOI `10.1038/s41586-025-09848-5` | up to 448 neutral atoms; below-threshold error correction; mid-circuit qubit re-use raising cycle rates by two orders of magnitude; dozens of logical qubits and hundreds of logical teleportations on [[7,1,3]] and [[16,6,4]] codes at constant internal entropy | **[read]** |
| E7 | Zhou, H., Zhao, C., Cain, M., et al., *Low-overhead transversal fault tolerance for universal quantum computation* | *Nature* **646** (2025), 303--308, DOI `10.1038/s41586-025-09543-5` | logical operations fault-tolerantly with a constant number of extraction rounds | **[read]** |
| E8 | Riverlane and Nature Research Intelligence, *The Quantum Error Correction Report 2026* | released 25 Nov 2026 | the field's own scorecard: publication growth and national shares; surface-code 1,156 papers against qLDPC +127%; patent families 27 to 169; ~$2.5bn tracked grants; DARPA QBI, ProQure, PROQCIMA, and the Commerce LOIs; cycle-time asymmetry between superconducting and ion or atom platforms | **[read]** |
| E9 | ASQC: Application-Aware Error Correction Codesign for Scientific Quantum Computing | Harvard Gazette, 20 Nov 2026; QuEra release, 23 Nov 2026 | a $12m DOE Genesis Mission Phase II award for AI-designed codes and decoders, tested on hardware at QuEra, Harvard and MIT; building on an April 2026 preprint by Lukin, Yelin et al. with a neural decoder reducing error rates by up to 17x, thousands of times faster | **[secondary]** |
| E10 | NIST draft guidance on post-quantum cryptography | reported Nov 2026 | deprecation of RSA and its cousins after 2030 and their disallowance after 2035 | **[secondary]** |
| E11 | The *Quantum Echoes* algorithm | *Nature* (October 2025) | a claimed 13,000x speedup on a task with classical structure | **[record]** -- to be read before use |

## D. What the ledger does not yet contain

The Infleqtion primary papers; and the physical books at C1 and C3. Neither
is used in the book: Infleqtion's numbers are available only as vendor
figures, and the books are used as evidence of what the market offers
rather than as technical support.

## D-ter. The threshold numbers, 29 November 2026

The surface-code threshold under circuit-level noise is now sourced, and
the three noise models must be kept apart, because they differ by an
order of magnitude and the confusion between them is one of the ways
headline numbers get inflated.

| Model | What is assumed | Threshold | Source |
|---|---|---|---|
| Code capacity | only data qubits fail; syndrome readout perfect | 0.1030 +/- 0.0001 | Fowler, Mariantoni, Martinis and Cleland, *Quantum Inf. Comput.* **14**, 529 (2014), arXiv:1311.5003 |
| Phenomenological | data and measurement errors | 0.0290 +/- 0.0001 | the same |
| Circuit level, depth-8 standard circuit | every gate, idle, preparation and measurement fails | 0.00502 +/- 0.00001 | the same |
| Circuit level, balanced noise | the same | 0.00576 +/- 0.00001 | the same |

Across the assumptions Fowler et al. survey, the circuit-level threshold
lies between 0.502(1) % and 1.140(1) % per gate. These are numerical
thresholds. The rigorous bounds are far smaller: Dennis, Kitaev, Landahl
and Preskill, *J. Math. Phys.* **43**, 4452 (2002), proved 1.14 % for
independent qubit and measurement errors and 1.7e-4 per qubit and time
step for the toric code with a CNOT syndrome-extraction circuit under
worst-case Pauli faults. The gap between the numerical threshold and the
rigorous one is the price of the proof, not a disagreement about the
physics, and the book says so.

## D-bis. Verification note, 29 November 2026

A1 was re-read in full from the arXiv PDF rather than from the authors'
release or a secondary tabulation. Five things changed, and they are the
load-bearing facts of the book:

1. **The qubit counts are the paper's.** "Distances d = 3, 5 and 7 require
   13, 37 and 73 qubits per memory experiment", read from the paper. The
   word *memory experiment* matters: these are the qubits used by one
   code block, including its syndrome ancillas.
2. **The code parameters fix the cost law exactly.** The triangular colour
   code has parameters [[(3d^2+1)/4, 1, d]]. With SWAP-superdense syndrome
   extraction the ancilla count equals the data count, so the physical
   qubits per logical qubit are exactly (3d^2 - 1)/2: 13, 37, 73 at
   d = 3, 5, 7. This is a derivation, not a fit.
3. **The normalisation of the headline number is now known.**
   LER = (n_F/n)/(r + 1/2) with r = 20, so 20.5. The half-round is the
   logical state preparation. Pooled over six logical Pauli bases.
4. **Lambda is a fitted parameter, not a ratio.** The paper fits
   log(LER(d)) = -(log(Lambda)/2) d + c. The naive endpoint ratio is
   5.5e-4/5e-6 = 110 over two doublings, i.e. about 10.5 per doubling; the
   uncertainty-weighted fit gives 12 (+3/-2). The other three decoders
   give Lambda = 11 (Frontier), 8 (round-token transformer) and 7 (CNN).
5. **Table I is transcribed.** Tesseract: d=3, 15,840 shots, 178 failures,
   5.5e-4; d=5, 21,600 shots, 17 failures, 3.8e-5; d=7, 29,000 shots, 3
   failures, 5e-6. The paper does not state a wall-clock syndrome-round
   duration, so the book will not quote one.
