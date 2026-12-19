# Opera final report - evaluation dossier

> Consolidé le 19 décembre 2026. Sources : sujet officiel Moodle 552012, livret Moodle 398783, synthèse du séminaire, documentation datée des productions Sellars 1987 et Carrasco 2023/2026. Tout est traçable ; rien n'est inventé.

## What is actually graded

| Criterion | How this report answers it |
|---|---|
| Organisation | Twelve-page PDF: title, abstract, TOC, seven numbered sections, comparative table, references. Each section starts on a new page |
| Rigueur de la pensée | One explicit thesis, tested on six moments, with a critical discussion of both stagings |
| Problématique et mots-clés | Interstice, répétition, non-résolution, rituel médiatique, allégorie, vulnérabilité des corps |
| Choix des exemples | Six threshold moments, each justified by what it reveals about the sound/text/body/image gap |
| Analyse | Convergence and divergence stated for each moment, not merely described |
| Langue | French prose, exact English quotations, straight apostrophes, no banned Unicode, careful source attribution |
| Parti pris | Carrasco judged more useful today because it exposes image-making; Sellars remains more operatic because it trusts musical irony |

## Decided corpus

- Opera: John Adams, *Nixon in China*, libretto by Alice Goodman.
- Staging 1: Peter Sellars, 1987, Houston / Brooklyn / Kennedy Center / Netherlands Opera.
- Staging 2: Valentina Carrasco, Opéra Bastille, 2023, revived 2026.
- Six moments: arrival, Mao meeting, banquet, opera-within-opera, Madame Mao aria, final scene.

## Limits

- The Moodle libretto ends before the true conclusion. The report says "final scene" and never invents a Nixon-Chou duet quotation.
- The Carrasco production is analysed from official and critical dated sources, not from a watched full-length recording.
- Onstage televisions are excluded from the 1987 analysis: they belong to later James Robinson productions.
- Every trace of the kernel and internal filenames stays out of the submitted prose.

## Build and verification

- `make check`: dash gate OK on tracked prose.
- `make build`: `build/main.pdf`, **12 pages**, about 4,500 words.
- Banned-codepoint scan: **0 hits** in `main.tex` and in `pdftotext build/main.pdf`.
- Rendered every page to PNG at 110 dpi and inspected all twelve images visually: title page, abstract page, TOC page, one page per numbered section, table page, references page. Layout is clean; no clipped title, orphaned section heading or broken table.
- Detectors after the final build on extracted PDF prose:
  - `uncanny`: 0.41 s, score 0.48, `mixed`.
  - `lynote-ai`: 0.11 s, score 37/100, `low_ai_likelihood`, 4,519 words.
  - `houtini-ai`: 10.62 s, XPU `en+fr`, mean AI score 0.5%, 1 AI / 197 human sentence labels.
- These are signals, not authorship proofs. No threshold was tuned and no prose was changed to evade a detector.

## Actions

- [x] Scaffold created with `main.tex`, style, Makefile, dash gate, logos.
- [x] Thesis, six-moment table and bibliography written.
- [x] Each section starts on a distinct page.
- [x] `make check` and `make build` pass.
- [x] Banned Unicode scan and three detectors run after the final build.
- [x] Every rendered page inspected visually.
- [x] PDF copied to the Gdrive `final/` folder.
- [x] Remotes set to GitHub `KpihX` and GitLab `kpihx-academic/k-x`.
- [x] Push executed GitLab first, then GitHub.
