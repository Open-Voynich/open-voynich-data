# Text statistics by scribe and language

Published scribe and language of each page beside the guess of a simple program, with controls.

**What it is for.** Test how well the text alone tells the published scribes apart, and what else could explain it.

- **Dataset id:** `scribe-statistics`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 233
- **Coverage:** 227 folio sides. The program was tested on pages of Scribes 1 to 3 with at least 40 paragraph words.
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [scribe-pages.csv](scribe-pages.csv) | 227 | 4.8 kB | scribe-pages: 8 columns |
| [scribe-pages.json](scribe-pages.json) | 227 | 28.0 kB | scribe-pages: 8 columns |
| [scribe-tests.csv](scribe-tests.csv) | 6 | 297 B | scribe-tests: 7 columns |
| [scribe-tests.json](scribe-tests.json) | 6 | 713 B | scribe-tests: 7 columns |
| [scribe-statistics-complete.json](scribe-statistics-complete.json) |  | 32.6 kB | All results, with the sheets of each test and the confusion matrix. |

## Data dictionary

### scribe-pages

One record for each `page`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `page` | string |  | Folio side in the notation of ZL 3b, such as f1r. Panels of a foldout count separately. |
| `sheet` | string, may be empty |  | Sheet of parchment: quire letter and number of the bifolium. |
| `section` | string, may be empty |  | Section by illustration, as in page-statistics. |
| `currier_language` | string, may be empty | one of `A`, `B` | Currier language, A or B. |
| `scribe` | string, may be empty |  | Scribe after Davis (2020). @ means more than one. |
| `currier_hand` | string, may be empty |  | Hand after Currier, where given. |
| `words` | integer | at least 0 | Paragraph words of the page. |
| `guess` | string, may be empty | one of `1`, `2`, `3` | Scribe 1, 2 or 3 as guessed by the program. Empty if the page was not tested. |

### scribe-tests

One record for each `test`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `test` | string |  | three: Scribes 1, 2, 3. herbal12, herbal25, herbal23: two scribes on plant pages. second, first: two subjects of Scribe 2 or 1. |
| `score` | number, may be empty | 0 to 1 | Mean share of right answers per class. Empty if it cannot be estimated. |
| `control_low` | number, may be empty | 0 to 1 | Lower end of the range of 95% of the controls. |
| `control_high` | number, may be empty | 0 to 1 | Upper end of the range of 95% of the controls. |
| `controls` | integer, may be empty | at least 0 | Number of controls. |
| `reached` | integer, may be empty | at least 0 | Controls that reach the score. |
| `p` | number, may be empty | 0 to 1 | Share of controls that reach the score, with the usual correction for sampled controls. |

## Method

Multinomial naive Bayes on groups of three characters. A whole sheet of parchment is held back at a time. The score is the mean share of right answers per class. Controls exchange the names between sheets.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Section, Currier language and scribe overlap strongly. A difference between two sections may come from any of them.
- The analysis is exploratory work of Open Voynich and has not been peer reviewed.
- Values are rounded to five significant digits, as in the published figures of the topic.
- The score measures agreement with the labels of Davis (2020). It cannot count writers.
- Nobody in the labels writes both languages, so scribe and language cannot be separated for Scribe 1.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011)

## Further reading

- https://openvoynich.com/discoveries/how-many-scribes
