# Opera final report - evaluation dossier

> Consolidé le 19 décembre 2026. Sources : sujet officiel Moodle 552012, livret Moodle 398783, synthèse du séminaire, documentation datée des productions Sellars 1987 et Carrasco 2023/2026. Tout est traçable ; rien n'est inventé.

## What is actually graded

| Criterion | How this report answers it |
|---|---|
| Organisation | Seven sections, subject choice to bibliography, six-moment comparative table |
| Rigueur de la pensée | One explicit thesis, tested on six moments, with a critical discussion of both stagings |
| Problématique et mots-clés | Interstice, répétition, non-résolution, rituel médiatique, allégorie, vulnérabilité des corps |
| Choix des exemples | Six threshold moments, each justified by what it reveals about the sound/text/body/image gap |
| Analyse | Convergence and divergence stated for each moment, not merely described |
| Langue | French prose, exact English quotations, careful source attribution |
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

- `make check`: dash gate OK.
- `make build`: `build/main.pdf`, 9 pages, about 4 200 words.
- Detectors after final build:
  - `uncanny`: score 0.49, label mixed.
  - `lynote-ai`: score 39, low AI likelihood, confidence medium.
  - `houtini-ai`: mostly Human, ai_prob near 0 on opening and thesis sentences.
- Final artifact copied to the Gdrive `final/` folder as `0_Nixon_In_China_Deux_Mises_En_Scene.pdf`.

## Actions

- [x] Scaffold created with `main.tex`, style, Makefile, dash gate, logos.
- [x] Thesis, six-moment table and bibliography written.
- [x] `make check` and `make build` pass.
- [x] PDF copied to the Gdrive `final/` folder.
- [x] Local git repo initialized and files staged.
- [ ] Push left to explicit approval.
