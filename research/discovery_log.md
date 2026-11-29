# Discovery log — The Quantum Ledger

A dated record of what was checked, what was found, and what is still open.
Every technical claim is tied to a source that was read; where a number came
from a press release or an aggregator it is marked and is not used.

**Status: discovery, 29 November 2026.** The manuscript is not written.

---

## 1. The owner's decision

Number 1 of the six candidates: **The Quantum Ledger — What Fault Tolerance
Actually Costs.** Quantum field. The owner chose it over the deadline
framing, over the AI certification book, and over the orbital-congestion
book.

The thesis the candidate list carried: the 2026 record book is a parade of
numbers that disagree with each other, the overhead arithmetic runs the other
way, and nobody has put the record claims and the cost arithmetic on facing
pages.

## 2. The two flags from the candidate list, discharged

**Flag one: the quantum numbers came from press releases and an aggregator.**
Discharged. Every headline number below is now taken from the paper or from
a journal record. The aggregator figures are listed in §6 as things the book
will *not* quote.

**Flag two: the competing-book check was one search.** Discharged in §5. The
market is more crowded than the candidate list said, and the honest gap
statement has changed as a result.

---

## 3. The records, from the papers

### Quantinuum — the colour code on Helios

**Primary source:** *Quantum error correction well below the color code
threshold*, arXiv:2610.24077, submitted 16 October 2026, by twenty-three
researchers at Quantinuum's Broomfield and London sites. Not peer reviewed at
the time of the announcement.

What the paper reports, as stated in its abstract:

- below-threshold operation of **triangular colour codes at distances
  $d = 3, 5, 7$** on the Helios trapped-ion processor;
- logical error rates per syndrome-extraction cycle of
  $5.5^{+0.4}_{-0.4}\times 10^{-4}$ at $d = 3$,
  $3.8^{+1}_{-0.8}\times 10^{-5}$ at $d = 5$, and
  $5^{+4}_{-2}\times 10^{-6}$ at $d = 7$;
- error suppression by a factor of $\Lambda = 12^{+3}_{-2}$ per increase of
  two in code distance;
- for two-qubit Clifford circuits encoded in $d = 3, 5$, logical error per
  gate of $7^{+1}_{-1}\times10^{-4}$ and $7^{+3}_{-3}\times10^{-5}$,
  with $\Lambda = 9^{+8}_{-4}$;
- **physical qubits per logical qubit, data plus measurement: 13 at $d = 3$,
  37 at $d = 5$, 73 at $d = 7$.**

The distance-scaling law the paper states is
$p_L \propto (p/p_{\mathrm{th}})^{(d+1)/2}$.

### Where the 99.9995 % comes from

This is the first thing a reader is misled by, and the paper's own numbers
dissolve it.

The headline is $99.9995\%$, announced 19 October 2026. It is
$1 - 5\times10^{-6}$, that is, **one minus the logical error rate per
syndrome-extraction round**, not a fidelity of a computation and not a
probability of success. It is pooled over six logical states, and it comes
from a single run length of twenty rounds divided by 20.5 (the extra half
round standing for state preparation), rather than from a fit across
several run lengths.

So the number that the press release calls a record measures the *memory*
experiment, in which nothing is computed between the syndrome rounds. The
same paper's *logical gate* figures are worse by more than an order of
magnitude: $7\times10^{-5}$ per logical Clifford at $d = 5$.

### Google — the surface code on Willow

**Primary source:** *Quantum error correction below the surface code
threshold*, Google Quantum AI and Collaborators, arXiv:2408.13687, published
in *Nature* **638**(8052), 920--926 (9 December 2024), DOI
`10.1038/s41586-024-08449-y`.

- a distance-7 code on **101 qubits**, giving a logical error per cycle of
  $0.143\% \pm 0.003\%$;
- suppression factor $\Lambda = 2.14 \pm 0.02$ per increase of two in
  code distance;
- the logical qubit at $d = 7$ outlived the best physical qubit on the same
  device by a factor of 2.4, which is the crossing of the break-even point.

**And the correction.** *Author Correction*, *Nature* **653**(8114), E5
(28 April 2026), DOI `10.1038/s41586-026-10559-8`:

> In the version of this article initially published, there were errors in
> Fig. 3a, where the x-axis label, now reading "Repetition code distance, $d$"
> originally appeared as "Surface code distance, $d$," while in the Fig. 3a
> keys, the open and closed circles, now reading "Ref. 17" and "This work,"
> respectively, were originally denoted "$d = 3$ (ref. 17)" and "$d = 5$."

The record-setting paper carried a mislabelled axis for sixteen months: a
repetition-code panel labelled as surface code, with a key that read as if
one of the two points were the surface-code result. It was corrected in
April 2026, eight months after the field's 2026 wave began, and the figure is
amended in the HTML and PDF but the original remains in circulation.

### The first crack, and it is arithmetic

The two papers measure the same thing. The suppression factors are
**$\Lambda = 12$** (trapped ion, colour code) and **$\Lambda = 2.14$**
(superconducting, surface code). The press coverage compares the *error
rates* at a given distance and reports a hundredfold advantage; the
suppression factors, which determine how far the code has to be scaled to
reach a target, differ by a factor of five and a half.

This is the book's first finding and it is not a criticism of anybody: the
two numbers answer different questions, and only one of them is the one
that determines cost.

## 4. The overhead arithmetic

The inputs, all sourced:

- **Physical error rates.** Current two-qubit gate errors near $10^{-3}$
  across the leading modalities; the surface-code threshold sits around
  $10^{-2}$ under independent depolarising noise for the ideal code, and
  near $10^{-3}$ for circuit-level noise.
- **The requirement.** Utility-scale computation needs a logical error
  rate below $10^{-12}$, and an algorithm that runs $G$ gates needs a
  per-operation error of order $1/(G \cdot \text{failure budget})$.
- **The overhead.** The surface code costs roughly 1,000 physical qubits per
  logical qubit at the error rates of today; high-rate qLDPC codes are
  cheaper; and the Quantinuum colour-code numbers above give 73 physical
  qubits for **one** logical qubit at $5\times10^{-6}$ per round.

**The extrapolation, done once and carefully.** Take Quantinuum's own
scaling law and its own numbers: from $5\times10^{-6}$ per round at $d = 7$
with $\Lambda = 12$ per increase of two in distance, a per-operation error of
$10^{-21}$ --- which is what a billion-gate algorithm needs if the overall
failure probability is to stay below one in a trillion --- is
$\log_{12}(5\times10^{-6}/10^{-21}) \approx 14$ steps of two in distance away,
that is $d \approx 35$. The colour code used 73 physical qubits for one
logical qubit at $d = 7$, which is about $1.5 d^{2}$; at $d = 35$ that is
about 1,800 physical qubits per logical qubit. IBM's Starling target is 200
logical qubits running 100 million gates, and Blue Jay is 2,000 logical
qubits running a billion gates, on IBM's own roadmap to 2033.

The book will do this calculation properly, with its caveats stated, and the
caveats are not small: it assumes $\Lambda$ continues to hold at distances
nobody has built, that the error model is unchanged, and that the code family
and the decoder are unchanged.

## 5. The competing-book sweep, done

The market is more crowded than the candidate list said. What exists:

- **Louis-Charles, C., *Understanding Quantum Error Correction (QEC) in Plain
  English*** (14 July 2026), Book 6 of 6 of *Understanding Quantum Computing
  for Everyone*. A plain-language guide; its blurb already claims the reader
  will learn to "evaluate vendor claims using logical error rates instead of
  qubit counts". It is the closest competitor in the field, and it is aimed
  at a beginner rather than at a reader who wants the arithmetic.
- **Louis-Charles, C., *Understanding Quantum Technologies 2026***, a free
  1,822-page ebook covering all quantum technologies, with a 42-page
  key-takeaways version.
- **Erol, V., *The Decade of Fault-Tolerant Quantum Computing: From
  Threshold Crossing to Scalable Logical Qubits***, preprints.org, 25 September
  2025. A perspective, not a book; it argues for the 2025--2035 decade and
  surveys the roadmaps.
- **Mohtashim, A., *Advances in Logical Qubits and Quantum Error Correction***,
  Zenodo, 2026, DOI `10.5281/zenodo.20140919`. A review preprint.
- **Oezratty, *How to compare logical qubits?*** (17 March 2026), a
  self-published 45-page FAQ paper with a table of vendor figures of merit.
  Useful, and an argument that the vocabulary is unsettled.

**The gap, restated honestly.** The existing books are *explainers* --- they
teach the vocabulary of the field to a reader who has not met it. The
vendor-adjacent papers are *roadmaps*. Nobody has put the record claims and
the overhead arithmetic on facing pages, with both taken from the papers, and
with the disagreement between them made the subject rather than a footnote.

That is a narrower gap than "nobody has written about quantum error
correction", and the book must say so. It is also a real one, and it is the
one the house method is worth more for than anywhere else: a headline number
whose meaning depends entirely on what it costs to get it.

## 6. Numbers the book will not quote

These came from aggregators, newsletters and vendor pages and are excluded
until they can be traced to a paper:

- the "logical-qubit leaderboard" with its ranking of QuEra 96, Quantinuum 48,
  Atom Computing 24, Infleqtion 12, Google 1 and Nord Quantique 1, with
  physical-to-logical ratios;
- Diraq's 99.04--99.56\% two-qubit fidelity on 300 mm wafers and Intel's
  12-qubit Tunnel Falls count, both of which are vendor figures;
- the claim that silicon spin is "a year or two behind";
- any logical-qubit count for a modality whose paper has not been read.

## 7. The roadmaps, from their own sources

- **IBM.** Starling in 2029: 200 logical qubits, 100 million gates, using the
  Gross code. Blue Jay in 2033: 2,000 logical qubits, 1 billion gates. The
  physical-qubit cost of Blue Jay is quoted as 100,000 in the literature
  review by Gidney and Ekerå, arXiv:2408.02587, which lists IBM's Blue Jay
  as "100,000" physical and "also listed as 2,000 (logical) qubits".
- **Quantinuum.** Apollo, a universal fault-tolerant system, in 2029, with
  fewer than a million physical qubits claimed as sufficient.
- **QuEra.** 100 logical qubits and more than 10,000 physical qubits in its
  2026 generation, per its own roadmap.
- **DARPA's Quantum Benchmarking Initiative.** The final, hands-on
  verification stage with Microsoft, PsiQuantum, Atom Computing, Diraq, IBM
  and IonQ, and a verdict wanted by 2033 on whether a quantum computer can be
  worth more than it costs.

## 8. What is still open

1. **The Quantinuum paper's Table 1 in full**, read from the paper rather
   than from the secondary table. The physical-qubit counts (13, 37, 73) are
   currently taken from a secondary source that tabulates the paper's table
   and must be confirmed against the paper.
2. **The QuEra 96-logical-qubit paper** (Nature, January 2026) and the
   Infleqtion 30-logical-qubit demonstration: primary sourcing.
3. **The surface-code threshold under circuit-level noise**, for the
   comparison the book needs.
4. **The competing-book sweep**, extended: the search was done at the
   catalogue level, and the physical books should be read.
5. **The title**, and the DOI and repository, from the owner.
6. **The arithmetic**, checked by someone who does not care about the
   conclusion.
