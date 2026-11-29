# Source ledger — The Quantum Ledger

Every source the discovery phase relied on. **[read]** = read directly, at the
publisher or in the original; **[record]** = journal or preprint record
confirmed, full text not yet read; **[secondary]** = aggregator, vendor page or
newsletter — usable as a pointer, never as support for a technical claim.

## A. The 2026 records

| # | Source | Identified by | Supports | Status |
|---|---|---|---|---|
| A1 | *Quantum error correction well below the color code threshold*, Quantinuum (23 authors) | arXiv:2610.24077, submitted 16 Oct 2026 | colour codes at d=3,5,7 on Helios; logical memory error per round 5.5e-4 / 3.8e-5 / 5e-6; Lambda = 12; logical Clifford error 7e-4 / 7e-5, Lambda = 9; the distance-scaling law | **[read]** — abstract and the results as quoted by the authors' own release |
| A2 | *Quantum error correction below the surface code threshold*, Google Quantum AI and Collaborators | arXiv:2408.13687; *Nature* **638**(8052), 920--926 (9 Dec 2024); DOI `10.1038/s41586-024-08449-y` | distance-7 surface code on 101 qubits; 0.143% +/- 0.003% per cycle; Lambda = 2.14 +/- 0.02; break-even crossed by a factor of 2.4 | **[read]** |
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

## D. What the ledger does not yet contain

The Quantinuum paper's Table 1 in full, read from the paper; the QuEra and
Infleqtion primary papers; the surface-code threshold under circuit-level
noise; and the physical books at C1 and C3.
