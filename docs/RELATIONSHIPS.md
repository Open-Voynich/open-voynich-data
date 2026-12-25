# Relationships

Every value on the left exists on the right. This is checked before each release. The same list for programs: [relationships.json](relationships.json).

| Table | Columns | points to | Columns |
| --- | --- | --- | --- |
| line-statistics | transliteration, page | page-statistics | transliteration, page |
| word-length-distribution | text | text-measures | text |
| page-groups | page | page-statistics | page |
| scribe-pages | page | page-statistics | page |
| word-ranks | text | text-vocabulary | text |
| frequent-words | text | text-vocabulary | text |
| letter-shares | text | text-vocabulary | text |
| network-links | first | network-words | word |
| network-links | second | network-words | word |

## Names that mean the same everywhere

- `page`: a folio side in the notation of the ZL transliteration, such as `f1r`. Panels of a foldout have a number, such as `f85r1`.
- `transliteration`: `zl` or `it`. Both describe the same pages. Compare them, never add them.
- `glyph`, `from`, `to`, `word`: written in EVA, a way to write the signs of the manuscript with Latin letters. The letters do not stand for sounds.

Before you join `page-statistics` or `line-statistics` with another table, choose one transliteration. Without that every page
appears twice.
