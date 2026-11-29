# Build notes — *The Quantum Ledger: What Fault Tolerance Actually Costs*

**Author:** Gerald Enrique Nelson Mc Kenzie
**Publisher:** Tico Internet LLC
**Edition:** 2026 First Edition
**Licence:** Apache License 2.0
**DOI:** 10.5281/zenodo.24659436
**Repository:** `github.com/lordxmen2k/The-Quantum-Ledger`
**Currency date of the facts:** 29 November 2026, 13:55 UTC

---

## 1. The deliverable

| | |
|---|---|
| Extent | **186 pages** (184 of text, plus the full-bleed front and back covers) |
| Trim | 6 × 9 in (432 × 648 pt) |
| Words | **37,401** |
| Structure | 28 chapters in 5 parts, plus front and back matter |
| Figures | 9 (5 computed charts, 4 schematic diagrams), all original |
| Tables | 17, all `tabularx`, all inside the measure |
| Glossary | 36 terms |
| Index | 60 headwords, 391 marks |
| Outline | 156 entries: part → chapter → section |
| Links | 649 clickable annotations (contents, index, cross-references) |
| Fonts | Outfit Regular/Bold and DejaVu Sans Mono, all embedded and subset |
| Images | 2 rasters, both the cover plates; everything else is vector |

## 2. The cover

The style was drawn **at random** from the house pool of fourteen, with
the draw and the seed recorded in `research/cover_draw.json`.

* **Seed material:** `The Quantum Ledger: What Fault Tolerance Actually Costs | Tico Internet LLC | 2026-11-30`
* **Seed:** `28681944072425766`
* **Method:** `int.from_bytes(sha256(seed_material)[:8], 'big') % 2**55`, then `random.Random(seed).randrange` on a shrinking list, fourteen draws
* **Drawn:** **woodcut / linocut**
* **Sanity check:** a fit for the subject. A ledger is a book, and a
  linocut is how old scientific plates were printed. The front plate is
  the numerator and the back plate the denominator, cut from one block
  on cream paper with a vermilion second colour carrying the target
  distance.
* **Not redrawn.** The draw was honoured and the plates were rebuilt in
  that idiom rather than the draw being repeated.

Both plates are 1800 × 2700 px at 300 DPI, written as PNG, with the
paper grain, the fibres and the carved displacement applied in
`build/make_cover_art.py`. The typography is set in LaTeX over the
plate, in ink on paper, so the cover text is vector and identical to the
book's own.

The front cover carries the full identity block: title, subtitle,
author, imprint, edition, licence and DOI. The back cover carries the
title, the subtitle, the blurb and the credits. Neither carries a
watermark, a logo, a badge or any service identifier; all four corners
of both plates were checked.

## 3. What the research changed

The Quantinuum paper was read in full from the arXiv PDF rather than
from the authors' release or a secondary tabulation, and five things
changed:

1. **The qubit counts are the paper's own** — 13, 37 and 73 per logical
   qubit, and the word is *memory experiment*.
2. **The cost law follows exactly.** The triangular colour code has
   parameters $\left[\!\left[(3d^{2}+1)/4,\;1,\;d\right]\!\right]$ and
   SWAP-superdense syndrome extraction uses as many ancillas as data
   qubits, so the physical cost is $(3d^{2}-1)/2$ — a derivation, not a
   fit, and it reproduces 13, 37 and 73 exactly.
3. **The normalisation of the headline figure is known.**
   $\mathrm{LER} = (n_F/n)/20.5$, with $r = 20$ and the half-round for
   state preparation, pooled over six logical bases.
4. **$\Lambda = 12^{+3}_{-2}$ is a weighted fit**, not the ratio of two
   measured points. The endpoint ratio is about 10.5 per doubling; the
   paper's other three decoders give 11, 8 and 7.
5. **Table I is transcribed** in full, with the shot counts and the
   confidence intervals.

Google's paper was read in the same way, which fixed the 101-qubit
configuration (49 data, 48 measure, 4 leakage removal), the cost law as
the paper states it ($2d^{2}-1$ physical qubits per logical qubit), and
the thresholds from Fowler and colleagues and Dennis and colleagues.

## 4. The central arithmetic, and what it rests on

From the papers' own numbers, with nothing added:

* Colour-code route: $d = 37$, and $(3\times37^{2}-1)/2 = $ **2,053**
  physical qubits per logical qubit.
* Surface-code route: $d = 117$, and $2\times117^{2}-1 = $ **27,377**.
* Ratio: about 13, at every budget, and it comes from a factor of 5.6 in
  the suppression factor rather than from today's error rates.
* Against a published record of 73 physical qubits per logical qubit.

Across the paper's own four decoders the distance moves from 37 to 45 and
the cost from 2,053 to 3,037. The spread is reported, not hidden.

## 5. Defects found and fixed during the build

Not shipped:

* **The optional argument of every `\item`** was malformed. In a
  mythbox — an itemize inside a tcolorbox — the optional argument is
  read as a macro argument and confuses the box; the house idiom is
  `\item \textbf{...}` with no bracket. In a description list the label
  must be the whole argument and must close on the same source line.
* **Four parts had their `\part{}` command after the `\chapter{}`**, which
  filed six chapters under the wrong part in the PDF outline. hyperref's
  own level check then had to be turned off, because it promotes a part
  that follows a section to the chapter level.
* **Every table overflowed the measure** by between 0.6 pt and 134 pt.
  All are now `tabularx` and reflow.
* **A display equation inside a tcolorbox** in two chapters, which the
  box cannot hold, and a display equation too wide for the measure in a
  third.
* **The back cover's credit block ran into the chart**, and the front
  cover's ran into the author name.

## 6. Verification

| Check | Result |
|---|---|
| `grep -c '^!' main.log` | **0** |
| `grep -c 'Missing character' main.log` | **0** |
| `grep -c 'Overfull' main.log` | **0** |
| `grep -cE 'Warning' main.log` | **0** |
| Every page rendered and looked at | 186 of 186 |
| `pdftotext -bbox` sweep | no word outside the text block other than the folios (in the footer by design) and the cover typography (outside the block by design) |
| Extracted text | no stray markup, no literal HTML, no unresolved markers |
| Bookmarks | 156 entries, correctly nested, matching the contents |
| Links | 649 clickable annotations, all resolving |
| Fonts | all embedded and subset |
| Images | 2, both 300 DPI cover plates |

Two apparent overlaps in the sweep were examined and dismissed: the
folio on every page, which sits below the text block by LaTeX's own
design, and the two subscripted labels in the syndrome figure, which
are vector glyphs inside a figure rather than running text.

## 7. Claims flagged as uncertain, and items for the owner

**Flagged in the text as uncertain, disputed or extrapolative:**

* Every distance above 37 and every cost above 2,053 physical qubits per
  logical qubit. The extrapolation runs five to seventeen times past the
  measured range, and Chapter 17 takes it apart link by link.
* The $\Lambda$ fit, whose uncertainty band the paper gives as
  $+3/-2$, and which the four decoders disagree about.
* The per-operation error, which depends on the number of syndrome
  rounds per logical operation — a quantity no source states, and which
  the book says so.
* The comparison of the two codes, which compares a colour code on a
  trapped-ion platform with a surface code on a superconducting one.
* The roadmaps' implied distances, which are computed from published
  physical-qubit counts and assume the cost laws of Chapter 12.

**Excluded, deliberately:**

* Any silicon-spin comparative claim. The 2026 record set contains no
  silicon-spin entry below threshold, and this house does not report a
  comparative position from a vendor figure.
* Any Infleqtion figure. The primary papers were not obtained in a form
  this house accepts, and none is used.
* Any wall-clock syndrome-round duration for the Quantinuum platform.
  The paper does not state one, and the book does not quote one.
* Vendor fidelity claims and foundry qubit counts with no paper behind
  them.

**For the owner:**

1. **The Zenodo DOI must be reserved before publication.** The DOI in
   this build, `10.5281/zenodo.24659436`, is the one the owner supplied;
   it must be minted and the record created, or the colophon and the
   copyright page will resolve to nothing. The same applies to
   `10.5281/zenodo.24635047` for *Nobody Has Checked*.
2. **The ISBN is a placeholder** — `978-1-0000-0000-0` — and is to be
   assigned on publication.
3. **Two source-reading gaps are recorded, not hidden.** The physical
   copies of the competing books marked *primary, record* in the
   reference list were not read; those works are used only as evidence of
   what the market offers. The Infleqtion primaries are missing.
4. **Three questions from the earlier titles remain unanswered** and
   apply to this one as well: whether the architecture is approved, the
   title as a confirmation, and whether the repository URL stays on the
   copyright page. This build keeps the repository URL on the copyright
   page and in the colophon, which is the house default for books one
   and two.

## 8. Files

| Path | What it is |
|---|---|
| `source/main.tex` | the master file |
| `source/preamble.tex` | identity, palette, type scale, page furniture |
| `source/frontmatter.tex` | half-title to "How to Use This Book" |
| `source/backmatter.tex` | what's next, glossary, references, further reading, index, acknowledgments, colophon |
| `source/chapters/ch01–ch28.tex` | the manuscript |
| `source/cover_front.tex`, `source/cover_back.tex` | the cover documents |
| `build/make_cover_art.py` | the linocut plates |
| `build/make_figures.py` | the five computed charts |
| `build/make_diagrams.py` | the four schematic diagrams |
| `build/insert_figures.py` | places the figure environments in the chapters |
| `build/fix_item_labels.py` | repairs the list labels |
| `build/rewrap.py` | re-wraps over-long source lines |
| `build/mark_index.py` | lays down the index marks |
| `research/discovery_log.md` | the dated research log |
| `research/source_ledger.md` | every source, marked verified or not |
| `research/cover_draw.json` | the cover draw |
| `output/The-Quantum-Ledger.pdf` | the book |
| `figures/cover_front.pdf`, `figures/cover_back.pdf` | the cover documents as PDFs |
| `figures/cover_front.png`, `figures/cover_back.png` | the covers at 300 DPI |

## 9. Repository

`https://github.com/lordxmen2k/The-Quantum-Ledger`, branch `main`. The
work is committed in semantic commits and pushed. Every commit in the
history is either research, a chapter, or a build fix, and each is
revertible on its own.
