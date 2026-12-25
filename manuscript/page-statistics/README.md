# Page statistics

Lines, words, glyphs and entropy of every folio side, with quire, section, Currier language and scribe.

**What it is for.** One row for each folio side: how much text it has and where it belongs in the book.

- **Dataset id:** `page-statistics`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 452
- **Coverage:** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [page-statistics.csv](page-statistics.csv) | 452 | 26.9 kB | page-statistics: 15 columns |
| [page-statistics.json](page-statistics.json) | 452 | 116 kB | page-statistics: 15 columns |

## Data dictionary

### page-statistics

One record for each `transliteration` and `page`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `page` | string |  | Folio side in the notation of ZL 3b, such as f1r. Panels of a foldout count separately. |
| `position` | integer | at least 1 | Place in the order of the file, from 1. |
| `quire` | string, may be empty |  | Quire letter, A to T without P and R. A is quire 1. |
| `section` | string, may be empty | one of `H`, `P`, `B`, `A`, `C`, `Z`, `S`, `T` | Section by illustration: H herbal, P pharmaceutical, B biological, A astronomical, C cosmological, Z zodiac, S stars, T text only. |
| `currier_language` | string, may be empty | one of `A`, `B` | Currier language, A or B. Empty if not classified. |
| `scribe` | string, may be empty | one of `1`, `2`, `3`, `4`, `5`, `@` | Scribe after Davis (2020), 1 to 5. @ means more than one. Empty if not classified. |
| `lines` | integer | at least 0 | Lines, labels and rings of body text. |
| `words` | integer | at least 0 | Words with every glyph legible. |
| `incomplete_words` | integer | at least 0 | Words with an illegible glyph. They are not in words. |
| `glyphs` | integer | at least 0 | Counted glyphs. |
| `illegible_glyphs` | integer | at least 0 | Illegible glyphs. They are not in glyphs. |
| `word_types` | integer | at least 0 | Different complete words on the page. |
| `glyph_types` | integer | at least 0 | Different glyphs on the page. |
| `entropy` | number, may be empty | at least 0 | Entropy of the glyphs of the page in bits per glyph. Empty without text. |

## Method

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Two transliterations of one page are two readings of one text, not two samples. Never add them up.
- Section, Currier language and scribe overlap strongly. A difference between two sections may come from any of them.
- Quire, section, language and scribe are published judgements, copied from ZL 3b. Open Voynich did not make them.
- Entropy grows with the amount of text. Do not compare pages of different length by it.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal)
- [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011)

## Further reading

- https://openvoynich.com/lab/glyph-atlas
