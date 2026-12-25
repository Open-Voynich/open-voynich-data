# Word group statistics

Groups of pages by shared words, their agreement with published labels, and how word information grows with text size.

**What it is for.** Study whether pages with similar words also share a subject, a scribe or a language.

- **Dataset id:** `word-group-statistics`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 368
- **Coverage:** 202 of 207 pages with paragraph text.
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [page-groups.csv](page-groups.csv) | 202 | 2.2 kB | page-groups: 3 columns |
| [page-groups.json](page-groups.json) | 202 | 7.8 kB | page-groups: 3 columns |
| [group-words.csv](group-words.csv) | 72 | 739 B | group-words: 3 columns |
| [group-words.json](group-words.json) | 72 | 2.7 kB | group-words: 3 columns |
| [label-agreement.csv](label-agreement.csv) | 4 | 244 B | label-agreement: 6 columns |
| [label-agreement.json](label-agreement.json) | 4 | 483 B | label-agreement: 6 columns |
| [information-curves.csv](information-curves.csv) | 90 | 1.7 kB | information-curves: 3 columns |
| [information-curves.json](information-curves.json) | 90 | 5.0 kB | information-curves: 3 columns |
| [word-group-statistics-complete.json](word-group-statistics-complete.json) |  | 33.0 kB | All results, with the word network and the shapes of all curves. |

## Data dictionary

### page-groups

One record for each `page`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `page` | string |  | Folio side in the notation of ZL 3b, such as f1r. Panels of a foldout count separately. |
| `words` | integer | at least 40 | Paragraph words that were used. |
| `group` | integer | 1 to 6 | Group from 1 to 6. The numbers have no order. |

### group-words

One record for each `group` and `rank`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `group` | integer | 1 to 6 | Group from 1 to 6. |
| `rank` | integer | at least 1 | Place by weight in the group. |
| `word` | string |  | Word in EVA. |

### label-agreement

One record for each `label`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `label` | string | one of `section`, `hand`, `language`, `both` | Published label: section, hand, language, or both (section and hand together). |
| `agreement` | number | -1 to 1 | Mean adjusted Rand index over ten starts. 1 is identical, 0 is chance. |
| `lowest` | number | -1 to 1 | Lowest of the ten starts. |
| `highest` | number | -1 to 1 | Highest of the ten starts. |
| `chance_95` | number | -1 to 1 | 95th percentile after exchanging labels between sheets. |
| `chance_highest` | number | -1 to 1 | Highest value after exchanging labels. |

### information-curves

One record for each `text` and `parts`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynich, latin, english, italian and timm: 10,406 words each. voynichWhole: all 34,780 words. |
| `parts` | integer | at least 2 | Number of equal parts of the text. |
| `bits_per_word` | number |  | Information of words about the part they stand in, above chance. |

## Method

Pages with at least 40 paragraph words of ZL 3b. Words are weighted by TF-IDF and pages compared by cosine. Six groups come from non-negative matrix factorization with ten starts. Labels are tested by exchanging them between whole sheets, 999 times. Information curves follow Montemurro and Zanette (2013).

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Section, Currier language and scribe overlap strongly. A difference between two sections may come from any of them.
- The analysis is exploratory work of Open Voynich and has not been peer reviewed.
- Values are rounded to five significant digits, as in the published figures of the topic.
- Groups are the result of one method and one number of groups. They are not topics in the sense of a subject.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011)
- [Montemurro, M. A. and Zanette, D. H. (2013). Keywords and co-occurrence patterns in the Voynich manuscript. PLOS ONE 8(6)](https://doi.org/10.1371/journal.pone.0066344) (Creative Commons Attribution 4.0 International)

## Further reading

- https://openvoynich.com/discoveries/meaning-without-reading
