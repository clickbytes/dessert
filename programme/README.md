# Programme BIG UNKNOWN

What, if anything, stands between FOUNDATION (λ touches zero below the Planck scale and never goes negative) and the measured world, and how to catch it. Brief: the agent prompt of 2026-12-08 (`suppl/`, kept outside version control: it is in Polish and carries the owner's working notes). Decision: [0016](../decisions/0016-programme-big-unknown.md).

The programme adds no new kind of object. Every computation is a study with a frozen plan; this folder holds what ties them together.

| file | what it is |
|---|---|
| [`KNOWLEDGE.md`](KNOWLEDGE.md) | phase 0: every claim the programme rests on, with its source, level and status; the residuals |
| [`SEARCH-DESIGN.md`](SEARCH-DESIGN.md) | phase 1: the closed list of hypotheses, the witness matrix, the order of work by expected bits |
| [`runs.jsonl`](runs.jsonl) | one line per run of any study, appended by `dessert.study.record`; a failed run is logged too |

## The roadmap

```
0  data            every run: manifest (plan hash, commit, device) + raw output + results.json + one line in runs.jsonl
                   conclusions are recomputed by scripts from raw data, never typed
1  phase 0         KNOWLEDGE.md: claims, differences from the brief, residuals                       done 2026-12-08
2  phase 1         P16: witness matrix and expected information (EIG) of every next step             -> SEARCH-DESIGN.md
3  phase 2         one study per item, in the order of P16
   3.A  P17        the top-mass meter with the NNPDF 2026 pole mass (read in full), D and z again
   3.B  P18        space A: point conditions among the five couplings, top mass hidden and predicted;
                   null from the coverage of all predictions; 16 processes
   3.C             residents: witness bounds to L3, direct searches, ledger v3
   3.D  P13        a target for the gauge meter (second witness for triplets and coloured scalars)
   3.E             SMASH as a full model; 3.F flavour textures; 3.G reduction "glue"; 3.H gravitational waves
4  after each      REPORT.md + REVIEW.md; update KNOWLEDGE.md, the witness matrix, the bits; re-rank by EIG
5  end             (a) >= 10 bits from two independent meters and a sealed prediction (stop for the owner), or
                   (b) the closed list is exhausted, the null stands, and the deciding measurements are listed
```
