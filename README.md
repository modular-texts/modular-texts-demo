# Modular Texts: hand coding and analysis of Greek technical texts

Courtney Roby, Cornell University. Materials from the workshop "Modular Texts in Antiquity"
(Newcastle University, November 18–19, 2026).

This repository holds the coding data, codebook and scripts behind a study of how ancient
scientific texts built from modules (problem collections, recipe books) deploy their objects
and methods. It covers four Greek texts: the pseudo-Heronian *Stereometrica*, Hero's *Metrica*,
Galen's *De compositione medicamentorum per genera* (book 2, chapters 12–20) and Dioscorides'
*De materia medica*.

## Try it without installing anything

The notebook reruns the two worked examples from the workshop handout (Stereometrica I.15;
Galen 15.21–23) and lets you change some of the coding decisions behind them. Open it in
your browser with either button; nothing is installed on your computer.

[![Open in Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/modular-texts/modular-texts-demo/HEAD?labpath=notebook%2Fmodular_texts_notebook.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/modular-texts/modular-texts-demo/blob/main/notebook/modular_texts_notebook.ipynb)

- **Binder** needs no account. The first launch can take a few minutes while it builds.
- **Colab** needs a Google account and starts faster.

Then choose *Run all* (Binder: *Run > Run All Cells*; Colab: *Runtime > Run all*). A full
run takes under a minute. To try a different setting, change the value in the first lines of
a cell and run that cell again. Your changes are not saved back to this repository.

## What is here

```
notebook/        the playable notebook
notes/           the codebook (codebook_draft.md)
data/derived/    the coding snapshot, the texts as coded, and the tables the notebook reads
src/             the scripts the notebook runs
```

- `data/derived/Modular Texts analysis - Quotation Manager.xlsx` is the Atlas.ti
  export of November 7, 2026; `atlas_quotations.csv` is the same export after checking. Coding
  is unfinished: this is a snapshot, not a final dataset.
- `notes/codebook_draft.md` sets out every code and rule, with a dated log of
  changes.
- `data/derived/*_for_atlas.txt` are the texts as imported into Atlas.ti
  (Heiberg 1914; Schöne 1903; Kühn; Wellmann), with the corrections listed beside them.

## Running it on your own computer

```
python3 -m pip install -r requirements.txt jupyterlab
jupyter lab notebook/modular_texts_notebook.ipynb
```

The notebook runs the scripts on a working copy in `notebook/outputs/work/`, so the snapshot
in `data/` is never overwritten.

### Known limitations

- This repository holds only what the notebook needs. The full working project (more
  scripts, figures and the Greek source files) is not yet public.
- Numerals written out in words (e.g. εἰκοστομόνα) are not converted; some OCR errors in
  numerals survive in the First1KGreek files.
- The scripts have the Hero and Galen codes built in. A version with the codebook in a
  configuration file, for use on other texts, is planned.

## License and citation

Code: MIT (`LICENSE`). Coding data and codebook: CC BY 4.0 (`LICENSE-data.md`). The Greek
texts come from public-domain editions via the
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek) project, under that project's
license (CC BY-SA 4.0).

Please cite: Courtney Roby, *Modular Texts coding data and scripts* (snapshot of November 7,
2026), https://github.com/modular-texts/modular-texts-demo. See also `CITATION.cff`.
