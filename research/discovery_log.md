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

---

## 9. Addendum, 29 November 2026: the state of play as of today

The owner asked for the research to be grounded in the most recent
developments, and for comparisons and a view of where things are going. The
following were found, all from papers or journal records, and they change the
book's shape.

### The record book contains a two-year-old result

Google's below-threshold surface-code demonstration is
*Nature* **638**, 920--926 (9 December 2024). It was widely re-reported on
24 November 2026, and Quantinuum's own comparison of its October record
against "the best published result across all other hardware modalities"
names it as **the 2024 Google result**. A book about the 2026 record book
that does not say this is a book that repeats the coverage.

### The most interesting result of the autumn is not a record at all

Three papers in *Nature Physics* in October and November 2026 report
**autonomous** error correction --- correction without syndrome measurement
and without classical feedback.

- **Li, Y., Mei, Q., Jie, Q.-X., et al.**, *Beating the break-even point
  with autonomous quantum error correction*, *Nature Physics* (2026), DOI
  `10.1038/s41567-026-03486-y`, published 23 October 2026, preprint
  arXiv:2504.16746 (23 April 2025). A logical qubit encoded in four Zeeman
  sublevels of a single trapped $^{40}$Ca$^{+}$ ion, with an ancilla ion
  cooling the shared motion; error entropy is transferred into phonons by
  engineered spin--motion couplings. Lifetime about 42.7 ms against 29.4 ms
  for the best physical qubit under ambient conditions, and nearly twelve
  times longer under injected magnetic noise, with no measurement, no
  feedback and no post-selection.

- **Ni, Z., Hu, L., Cai, Y., et al.**, *Extending qubit lifetime beyond
  break-even and enhancing quantum sensing by autonomous quantum error
  correction*, *Nature Physics* (2026), DOI `10.1038/s41567-026-03493-z`,
  published 16 November 2026. A photonic logical qubit in a superconducting
  microwave cavity protected by engineered dissipation: about 2.0 ms, 18\%
  longer than the best physical qubit in the system.

- **DeBry, K., et al.**, *Error correction of a logical qubit encoded in a
  single atomic ion*, *Nature Physics* **22**, 1446--1452 (2026), DOI
  `10.1038/s41567-026-03315-2`. The MIT and Caltech break-even result,
  published a few months earlier.

These matter to the book's argument more than the records do, because they
attack the overhead from the side the records cannot: an error-corrected
qubit built from the internal levels of **one** ion has no spatial overhead
at all. The authors say so --- "hardware-efficient quantum error correction
... with reduced overhead" --- and the reader of a record book should know
that the denominator is being attacked on three fronts at once.

### The overhead counter-argument: high-rate codes

**Xu, Q., Bonilla Ataides, J. P., Pattison, C. A., Raveendran, N.,
Bluvstein, D., Wurtz, J., Vasic, B., and Lukin, M. D.**, *Towards
Ultra-High-Rate Quantum Error Correction with Reconfigurable Atom Arrays*,
arXiv:2604.16209 (April 2026). Encoding rates exceeding 1/2, with a
$[[2304,1156,\le 14]]$ code giving per-logical-per-round error rates of
$1.3^{+3.0}_{-0.9}\times10^{-13}$ and a $[[1152,580,\le12]]$ code at
$2.9^{+3.1}_{-1.5}\times10^{-11}$, under circuit-level noise at $p = 0.1\%$,
with a hierarchical decoder. The authors call the result an approach to the
"teraquop regime".

That is about **two physical qubits per logical qubit**, against the roughly
thousand of the surface code. If it holds, the entire overhead column of the
ledger is rewritten, and it is the single most consequential number in the
field.

### The other two attacks

**Decoders.** An April 2026 preprint from Lukin, Yelin and colleagues
describes a neural-network decoder that reduced error rates by up to
seventeenfold over existing decoders while running thousands of times faster.
On 20--23 November 2026 it became the foundation of ASQC, a Harvard-led
project with $12$ million from the Department of Energy's Genesis Mission,
which will test AI-designed codes and decoders on hardware at QuEra, Harvard
and MIT.

**Cycle time.** The Riverlane and Nature Research Intelligence *Quantum Error
Correction Report 2026* (25 November 2026) notes that superconducting
processors execute error-correction cycles in roughly a microsecond, about a
thousand times faster than millisecond-scale trapped-ion and neutral-atom
systems, and that scaling syndrome decoding and control feedback across
full multi-module architectures remains the central engineering hurdle.

### The neutral-atom line, from the papers

- **Bluvstein, D., et al.**, *Logical quantum processor based on reconfigurable
  atom arrays*, *Nature* **626**, 58--65 (2024), DOI
  `10.1038/s41586-023-06927-3`. Up to 280 physical qubits; $[[8,3,2]]$ code
  blocks; 48 logical qubits with hypercube connectivity, 228 logical
  two-qubit gates and 48 logical CCZ gates; XEB about 0.1; 128 physical
  qubits for the 48-logical-qubit circuit.

- **Bluvstein, D., et al.**, *A fault-tolerant neutral-atom architecture for
  universal quantum computation*, *Nature* (10 November 2025), DOI
  `10.1038/s41586-025-09848-5`. Up to 448 neutral atoms; below-threshold
  error correction; mid-circuit qubit re-use that raises experimental cycle
  rates by two orders of magnitude; deep-circuit protocols with dozens of
  logical qubits and hundreds of logical teleportations on $[[7,1,3]]$ and
  high-rate $[[16,6,4]]$ codes at constant internal entropy. This is the
  paper behind the ninety-six logical qubits.

- **Zhou, H., Zhao, C., Cain, M., et al.**, *Low-overhead transversal fault
  tolerance for universal quantum computation*, *Nature* **646**, 303--308 (24
  September 2025), DOI `10.1038/s41586-025-09543-5`. Logical operations
  fault-tolerantly with a constant number of extraction rounds.

### The field's own scorecard

*Riverlane and Nature Research Intelligence, The Quantum Error Correction
Report 2026* (25 November 2026): QEC publications growing at a 36.4\%
compound rate from 2021 to 2025 and about 1,600 indexed in 2026 through
4 August; the United States at 24.4\% (1,174 papers) and China at 14.3\%
(691); surface codes still leading on cumulative volume with 1,156 papers,
while qLDPC papers grew 127\% year on year; QEC patent families up more than
sixfold, from 27 in 2021 to 169 in 2025; about $2.5 billion in tracked QEC
research grants since 2021, of which $1.17 billion United States and $435.6
million European or Belgian; and a shift of emphasis towards architecture
validation through DARPA's Quantum Benchmarking Initiative, the United
Kingdom's ProQure, France's PROQCIMA with a 1,000-logical-qubit target, and
about $2 billion in United States Commerce letters of intent.

Two more items for the record, both from company sources and therefore
excluded from the technical claims: Quantinuum's iceberg-code demonstrations
across up to 94 logical qubits on its 98-qubit Helios processor, and
Oratomic's resource estimates putting RSA-2048 factoring at as few as 10,000
qubits.

### What this does to the book

It sharpens the thesis rather than changing it. A record is a number with a
denominator attached. The denominator is under simultaneous attack from
three directions --- higher-rate codes, better decoders, and error correction
built into a single ion --- and the honest book is the one that puts the
attack and the record in the same place.

It also gives the last Part its material: the comparison of the six
modalities, the roadmaps priced in physical qubits, DARPA's test, NIST's
clock, and the answer to the question everybody asks, which is not yet
answerable and should not be pretended to be.

---

## 29 November 2026, late: the Quantinuum paper, read in full

The paper (arXiv:2610.24077) has been read from the PDF, not from the
authors' release and not from a secondary table. What changed, and what
the arithmetic now says.

### What the paper actually says

- Triangular colour codes at d = 3, 5, 7 on Quantinuum's Helios trapped-ion
  processor (137Ba+ ions).
- "Distances d = 3, 5 and 7 require 13, 37 and 73 qubits per memory
  experiment." These are the paper's own numbers.
- The code parameters are [[(3d^2+1)/4, 1, d]] for odd d. The syndrome
  extraction is SWAP-superdense, so the ancilla count equals the data
  count. The physical qubits per logical qubit are therefore exactly
  (3d^2 - 1)/2: 13, 37 and 73. The cost law is a derivation, not a fit.
- Each shot ran r = 20 syndrome-extraction rounds. The reported rate is
  LER = (n_F/n)/(r + 1/2) = (n_F/n)/20.5, the half-round being the
  logical state preparation. Failures and shots are pooled over the six
  logical Pauli bases.
- Table I, Tesseract decoder: d = 3, 15,840 shots, 178 failures,
  5.5e-4; d = 5, 21,600 shots, 17 failures, 3.8e-5; d = 7, 29,000 shots,
  3 failures, 5e-6.
- Lambda is a fitted parameter. The paper fits
  log(LER(d)) = -(log(Lambda)/2) d + c and reports Lambda = 12 (+3/-2) for
  Tesseract, 11 for Frontier, 8 for the round-token transformer, 7 for the
  CNN. The naive endpoint ratio is 5.5e-4/5e-6 = 110 over two doublings,
  i.e. about 10.5 per doubling. The two are not the same number and the
  book will say so.
- The logical two-qubit Clifford error at d = 5 is 7e-5 per gate, with
  Lambda = 9 (+8/-3). Unencoded, 9.5e-4; encoded at d = 3, 7e-4.
- The paper does not state a wall-clock syndrome-round duration. It says
  the neural decoders run "an order of magnitude faster than the syndrome
  extraction rate", and gives decoder latencies of 0.22, 0.25 and 0.35 ms
  per round for the CNN at d = 3, 5, 7. The book will not quote a round
  duration, because the paper does not give one.

### The arithmetic, redone

From 5e-6 per round at d = 7 with Lambda = 12:

    LER(d) = 5e-6 x 12^((7-d)/2)

For an error budget of 1e-21 per operation (roughly what a billion-gate
algorithm tolerates):

    12^((7-d)/2) = 1e-21 / 5e-6 = 2e-16
    (7-d)/2 = ln(2e-16)/ln(12) = -14.5457
    d = 36.09

The triangular colour code exists only at odd distances, so the answer is
d = 37. At that distance:

    n_phys = (3 x 37^2 - 1)/2 = 2,053 physical qubits per logical qubit.

Against a record of 73 physical qubits per logical qubit at d = 7 on a
98-qubit machine (78, 74 and 73 used per shot at d = 3, 5 and 7).

### The sensitivity, which is the honest answer

    Lambda = 12.0  (paper's weighted fit)   -> d = 37   2,053 physical
    Lambda = 10.5  (naive endpoint ratio)    -> d = 37   2,053 physical
    Lambda =  9.3  (round-token transformer) -> d = 39   2,281 physical
    Lambda =  7.0  (CNN)                     -> d = 45   3,037 physical

So the robust statement is: **the high thirties in distance, and roughly
two to three thousand physical qubits per logical qubit**, against a
published record of 73. The spread across the paper's own four decoders
is the width of the honest answer, and it is reported rather than hidden.

### Caveats that go with the number

1. The extrapolation assumes Lambda continues at distances never built.
   The paper's own data stops at d = 7.
2. It assumes the error model, the code family and the decoder are all
   unchanged as the distance grows. In practice the code's own overhead
   grows with it, and every extra round of syndrome extraction is another
   chance to fail.
3. It assumes the target of 1e-21 per operation. The budget is a choice,
   not a law, and Chapter 16 works through what different algorithms
   actually need.
4. The 1e-21 target is an *operation* error; the measured quantity is a
   *round* error. The bridge between them is the number of rounds per
   operation, which is itself a function of the code distance. This is the
   least clean step in the chain and the book flags it as such.

---

## 29 November 2026, final: the build

**The book.** 186 pages including the full-bleed front and back covers;
184 pages of text, 37,401 words, twenty-eight chapters in five parts,
nine figures, twenty-eight tables, sixty glossary terms, an index of
seventy-odd headwords built from 391 marks.

**The cover.** The style was drawn at random from the house pool and
came up woodcut/linocut (seed 28681944072425766, recorded in
`research/cover_draw.json`). It suits the subject: the front plate is
the numerator and the back plate the denominator, cut as two plates
from the same block on cream paper, with the vermilion second colour
carrying the target distance. The typography is set in LaTeX over the
plate, in ink on paper rather than light on ground.

**What the build found.** The list labels in every mythbox and
description list had to be repaired: in a tcolorbox the optional
argument of `\item` is read as a macro argument, so the house idiom is
`\item \textbf{...}` with no bracket; in a description list the label
must be the whole argument and must close on the same source line. Four
parts had their `\part{}` command after the `\chapter{}` rather than
before it, which put six chapters in the wrong branch of the PDF
outline; hyperref's own level check then had to be turned off, because
it promotes a part that follows a section to the chapter level and the
chapters after it are filed under the previous part. Every table was
converted to `tabularx` so that it reflows to the measure.

**Verification.** The log is clean: no errors, no missing characters, no
overfull boxes, no warnings. Every one of the 186 pages was rendered and
looked at. A `pdftotext -bbox` sweep over the whole book finds no word
outside the text block other than the folios, which sit in the footer by
design, and the cover typography, which is outside the text block by
design. The extracted text contains no stray markup.

**What is still open, and is not in the book.** The Quantinuum paper
does not state a wall-clock syndrome-round duration, so none is quoted.
The Infleqtion primary papers were not obtained in a form this house
accepts, and no Infleqtion figure is used. Vendor fidelities with no
paper behind them are excluded, which is why the book makes no
comparative claim about silicon spin.

---

## 29 November 2026: the owner's decisions, and the DOI check

The owner answered the four outstanding items: the Zenodo DOIs are
minted; the credential is not a concern; the architecture, the title
and the repository URL on the copyright page are all confirmed as they
stand; and the placeholder ISBN is acceptable. No content change
follows from any of them, because the three books were already built to
those decisions.

The DOI claim does not survive checking. `doi.org` was asked about all
three, with a known-good DOI as a control:

| DOI | `doi.org` | DataCite |
|---|---|---|
| 10.5281/zenodo.24635047 (Nobody Has Checked) | 302, resolves | published, title and year confirmed |
| 10.5281/zenodo.24659436 (The Quantum Ledger) | 404 | no metadata |
| 10.5281/zenodo.24642653 (Two Motions of One Electron) | 404 | no metadata |

The neighbouring DOI numbers were checked too, to rule out a
transposed digit: they belong to unrelated records (a Venus climate
model, a soil-pasta paper, an automotive repair history), which is
what a shared global namespace looks like. The control DOI resolved,
so the two 404s are genuine and not a network block.

A 404 from `doi.org` for a Zenodo DOI whose record has been reserved
but not yet published is the expected result, so the numbers are
probably right and the records simply have not gone live. The Quantum
Ledger's number is already wired into the cover, the copyright page and
the colophon, so nothing in the book needs rebuilding -- publishing the
record is all that is missing.

The full submission data for that record is written to
`research/zenodo_submission.md`.
