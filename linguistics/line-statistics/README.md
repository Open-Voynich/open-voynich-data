# Line statistics

Words and glyphs of every line, with its place on the page and in the paragraph. No text.

**What it is for.** One row for each line of text, for work on lines and paragraphs as units.

- **Dataset id:** `line-statistics`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 10,600
- **Coverage:** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [line-statistics.csv](line-statistics.csv) | 10,600 | 384 kB | line-statistics: 11 columns |
| [line-statistics.json](line-statistics.json) | 10,600 | 2.0 MB | line-statistics: 11 columns |

## Data dictionary

### line-statistics

One record for each `transliteration` and `page` and `line`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `page` | string |  | Folio side in the notation of ZL 3b, such as f1r. Panels of a foldout count separately. |
| `line` | integer | at least 1 | Number of the line in the transliteration, by page. |
| `type` | string |  | Kind of text in IVTFF: P paragraph, L label, C circle, R radius, with a second letter for details. |
| `paragraph` | integer, may be empty | at least 1 | Number of the paragraph on the page. Empty outside paragraphs. |
| `paragraph_position` | string, may be empty | one of `first`, `middle`, `last`, `only` | Place of the line in its paragraph. only: a paragraph of one line. |
| `special` | boolean |  | Special writing, left out of the other datasets. |
| `words` | integer | at least 0 | Words with every glyph legible. |
| `incomplete_words` | integer | at least 0 | Words with an illegible glyph. They are not in words. |
| `glyphs` | integer | at least 0 | Counted glyphs. |
| `illegible_glyphs` | integer | at least 0 | Illegible glyphs. They are not in glyphs. |

## Method

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out. Here lines of special writing are kept and marked.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Two transliterations of one page are two readings of one text, not two samples. Never add them up.
- Lines of special writing are listed with special = true. The other datasets leave them out.
- Paragraph limits are marks of the transcribers.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal)

## Further reading

- https://openvoynich.com/lab/glyph-atlas
