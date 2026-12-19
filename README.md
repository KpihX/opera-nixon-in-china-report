# opera-nixon-in-china-report

Final report for HSS 51A08, Découverte de l'Opéra. Subject 4: comparison of two stagings of John Adams's *Nixon in China*, Peter Sellars (1987) and Valentina Carrasco (Opéra Bastille, 2023, revived 2026).

## Contract

Markdown owns the evaluation dossier and the public contract. LaTeX owns the submitted prose. `AGENTS.md` is the single reference for thesis, structure, source rules and build behaviour. No separate RULES.md or SOURCES.md.

## Layout

```
main.tex                  # single-file report
polytechnique.sty         # official X style
Makefile                  # check then build
scripts/check-dashes.sh   # canonical prose dash gate
assets/x/                 # official logo PDFs
refs/SOURCES.md           # dated source list with stable URLs
FINAL.md                  # traceable evaluation dossier
AGENTS.md                 # single reference
build/main.pdf            # generated deliverable
```

## Build

```bash
make check
make build
```

`make check` runs the dash gate first. `make build` compiles with `latexmk` into `build/main.pdf`. The generated PDF alone is copied to the Gdrive course folder `final/`.

## Source discipline

Every quotation in the report has a dated source. English quotations are left in English. The Moodle libretto is incomplete at the end of Act III and is never used to support a final Nixon-Chou duet quotation. The 1987 analysis uses contemporary sources; the Carrasco analysis uses official and reviewed sources from 2023 and 2026.

## Provenance and AI disclosure

Research assistance was used to collect and cross-check published sources. All claims were verified against the dated URLs listed in `refs/SOURCES.md` and in the report bibliography. No unpublished personal material or internal course filename appears in the submitted prose.
