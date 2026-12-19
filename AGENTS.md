# AGENTS.md - opera-nixon-in-china-report

This file is the single reference for the report's thesis, structure, style and build contract. It replaces the need for separate RULES.md, SOURCES.md or DECK_CONTRACT.md. Every prose change in `main.tex` must be reflected here and in `README.md` in the same edit.

## Identity and thesis

HSS 51A08, Découverte de l'Opéra. Devoir final, sujet 4: choose one opera, compare two stagings, explain the chosen moments, and assess how dramatic organization, musical organization and staging choices converge or diverge.

Work: **John Adams, *Nixon in China*** (libretto by Alice Goodman). Stagings compared: **Peter Sellars, 1987** (Houston, BAM, Kennedy Center, Netherlands Opera) and **Valentina Carrasco, Opéra Bastille, 2023, revived 2026**.

Thesis: in *Nixon in China* the repetitive musical organization creates a continuous present without tonal resolution; the drama replaces resolved conflict with televised rituals; the staging does not comment a hidden truth, it chooses where to make visible the interstice between word, sound, body and image. Sellars literalizes the media image and its irony; Carrasco replaces literalism with allegory and bodily vulnerability. Comparison measures the distribution of the same gap, not the political correctness of either production.

## Structure constraint

`main.tex` is canonical and single-file. Every `\section` begins with `\clearpage`; title, abstract, table of contents and bibliography each occupy their own page. Sections must remain in this order:

1. Choix du sujet, corpus et méthode
2. Cadre: l'interstice, la répétition et l'imaginaire politique
3. Sellars 1987: le dispositif du direct
4. Carrasco 2023-2026: le dispositif de l'allégorie
5. Six moments, deux dispositifs
6. Discussion: ce que la comparaison déplace
7. Conclusion
8. Bibliographie

The six moments are non-negotiable: arrival, Mao meeting, banquet, opera-within-opera, Madame Mao aria, final scene. Each section must state convergence and divergence, not only describe.

## Source and truth rules

- The Moodle libretto ends before the true end of Act III: never quote a final Nixon-Chou duet as if it were in the file. Call it the final scene and quote only `morning grass`.
- Attribute staging details to their source: Adams notes, Nonesuch credits, contemporary reviews for 1987; official Opéra de Paris pages, Duplay, AP, OperaWire, Télérama and Opera Today for Carrasco.
- Do not attribute onstage television sets to Sellars: they belong to later James Robinson productions.
- Do not claim to have watched the 2026 revival; it is documented through dated reviews.
- Keep every trace of the kernel, internal filenames and machine paths out of the submitted prose. Author identity appears only in the LaTeX title block.

## Language and typography

Written in French. ASCII hyphens only. No em dashes, no en dashes, no curly quotes, no Unicode bullets or arrows, no LaTeX `~` non-breaking spaces. The dash gate and a banned-codepoint scan are mandatory before build. Apostrophes are kept straight with `\catcode` and `\textquotesingle`. English quotations remain in English with a French framing sentence.

## Build contract

```make
check:   sh scripts/check-dashes.sh
build:   check, then latexmk to build/main.pdf
```

The deliverable is `build/main.pdf`. The final PDF alone is copied to the Gdrive course folder `final/` as `0_Nixon_In_China_Deux_Mises_En_Scene.pdf`. Push is manual: GitLab first, then GitHub, never `origin`.
