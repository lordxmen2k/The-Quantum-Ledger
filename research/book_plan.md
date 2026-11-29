# Research plan — The Quantum Ledger

**Working title:** *The Quantum Ledger*
**Subtitle:** *What Fault Tolerance Actually Costs*
**Field:** Quantum computing and physics. Inside the standing three-field list.

**Status: discovery complete, 29 November 2026.** The discovery research is
done (`discovery_log.md`, `source_ledger.md`); the competing-book sweep is
done and the gap statement has been narrowed accordingly; the 2026 numbers
are sourced to papers. Nothing is written. Two items are still open on the
owner's side: the DOI and the repository (§7).

---

## 1. The claim the book makes

**A logical-qubit record is a number with a denominator attached, and the
denominator is the part that matters.**

The 2026 record book is a parade of impressive figures: 99.9995 % logical
fidelity, a distance-7 code on 101 qubits, 96 verified logical qubits, a
suppression factor of twelve. Each is true, and each is about a different
thing. Put them next to the overhead arithmetic — how many physical qubits a
logical qubit costs, how far the code has to be scaled to reach a per-
operation error that an algorithm can tolerate — and the parade becomes a
ledger with a balance that nobody has written down.

The book does two things with that. First, it separates the measures that
the field's vocabulary runs together: fidelity per round, logical error per
gate, suppression factor, encoding rate, break-even ratio, logical-qubit
count, and the error budget an algorithm actually needs. Second, it does the
arithmetic, from the papers' own numbers, and states the caveats as
carefully as the conclusion.

## 2. Why this is the gap, and what it is not

The gap is **not** that nobody has written about quantum error correction.
The sweep found at least five recent books and papers on the subject, and one
of them --- Louis-Charles, *Understanding Quantum Error Correction (QEC) in
Plain English* --- already teaches the reader to "evaluate vendor claims
using logical error rates instead of qubit counts".

The gap is that the existing books are **explainers** --- they teach the
vocabulary of the field to a reader who has not met it --- and the
vendor-adjacent papers are **roadmaps**. Nobody has put the record claims
and the overhead arithmetic on facing pages, with both taken from the
papers, and with the disagreement between them as the subject.

## 3. The three findings the book rests on

**Finding one: the two 2026 records measure different things, and the
comparison everybody makes is not the comparison that matters.**
Quantinuum's colour-code result gives $\Lambda = 12$ per two in code
distance; Google's surface-code result gives $\Lambda = 2.14$. The press
coverage compares the *error rates* and reports a hundredfold advantage; the
suppression factors, which determine how far the code must be scaled,
differ by a factor of five and a half.

**Finding two: the headline number is a per-round memory figure.**
The 99.9995 % is one minus the logical error rate per syndrome-extraction
round, pooled over six logical states, from a single run length of twenty
rounds divided by 20.5. The same paper's logical *gate* error is more than
an order of magnitude worse. A number that measures the memory experiment is
not a number that measures the computation.

**Finding three: the apparatus is more carefully labelled than the
headlines.** The record-setting surface-code paper carried a mislabelled
figure --- a repetition-code panel labelled "Surface code distance, $d$",
with a key that read as if one point were the surface-code result --- for
sixteen months, and it was corrected only on 28 April 2026.

## 4. The reader, and the level

Technical, with the mathematics inline and every concept from first
principles, at the house standard. Two audiences: the graduate student or
engineer who has to decide whether a vendor's milestone means anything, and
the researcher who wants the arithmetic to be right.

The mathematics the book needs and will develop: the three-qubit bit-flip
code, the stabiliser formalism, the syndrome, the threshold theorem's
statement and what it does and does not say, the distance-scaling law
$p_L \propto (p/p_{\mathrm{th}})^{(d+1)/2}$, the surface code's geometry
and its $d^2$ cost, the colour code's geometry and its $1.5d^2$, high-rate
qLDPC codes and their smaller overhead, and decoding as the real-time
bottleneck.

## 5. The sources the book will stand on

The two record papers (arXiv:2610.24077 and *Nature* 638, 920--926, with
its April 2026 correction), the 2026 decoding literature, the overhead
review, the IBM roadmap with its physical-qubit cost from
arXiv:2408.02587, QuEra's roadmap, DARPA's benchmarking initiative, and the
five competing books. Full list in `source_ledger.md`.

## 6. Provisional architecture

| Part | Chapters | Content |
|---|---|---|
| I | 1–5 | **The measures.** What a logical qubit is; the three-qubit code and the syndrome; stabilisers and why the distance is the distance; the threshold theorem, stated carefully; the measures the field runs together and what each one means |
| II | 6–11 | **The records.** Google below threshold, and the figure that was mislabelled for sixteen months; Quantinuum below the colour-code threshold, and where 99.9995 % comes from; the modalities --- superconducting, trapped ion, neutral atom, silicon spin, photonic, bosonic --- and their codes; the readouts the papers actually give, side by side |
| III | 12–18 | **The arithmetic.** The cost of a logical qubit in physical qubits, by code family; the distance-scaling law and what it assumes; the error budget of an algorithm and the per-operation error it implies; the extrapolation, done from the papers' own numbers; the caveats; the roadmaps, priced |
| IV | 19–24 | **The industry.** Who is building what, and on what arithmetic; DARPA's test; the vocabulary problem --- logical qubits, qubits, fidelity, and the units of comparison; what a reader should ask of a milestone, and how to read the footnotes |
| V | 25–28 | **What remains open.** The decoder; the error model; the assumption nobody has tested at scale; and the honest answer to "when will this work" |

## 7. What is needed from the owner

1. **The Zenodo DOI.** It goes in one field, `\bookDOI`, and in the cover
   artwork, the copyright page and the colophon. The build currently carries
   `10.5281/zenodo.PENDING`.
2. **The GitHub repository URL.** The build currently carries
   `github.com/lordxmen2k/PENDING`. The remote is to be set and the work
   pushed.

## 8. What still has to be verified before a word is written

1. The Quantinuum paper's Table 1 in full, read from the paper rather than
   from a secondary table.
2. The QuEra and Infleqtion primary papers.
3. The surface-code threshold under circuit-level noise.
4. The two physical competing books, read.
5. The arithmetic, checked by somebody who does not care about the
   conclusion.
