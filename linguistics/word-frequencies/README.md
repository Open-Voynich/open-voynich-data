# Word frequency statistics

Every transcribed word with its count, length and number of pages.

**What it is for.** The vocabulary of the manuscript with counts, for tests of word statistics.

- **Dataset id:** `word-frequencies`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 16,245
- **Coverage:** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [word-frequencies.csv](word-frequencies.csv) | 16,245 | 270 kB | word-frequencies: 5 columns |
| [word-frequencies.json](word-frequencies.json) | 16,245 | 1.2 MB | word-frequencies: 5 columns |

## Data dictionary

### word-frequencies

One record for each `transliteration` and `word`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `word` | string |  | Transcribed word in EVA. |
| `count` | integer | at least 1 | Number of occurrences. |
| `length` | integer | at least 1 | Length in glyphs. |
| `pages` | integer | at least 1 | Folio sides with this word. |

## Method

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Two transliterations of one page are two readings of one text, not two samples. Never add them up.
- A transcribed word is the text between two spaces. Whether it is a word of a language is not known.
- The list gives no order of words. The text cannot be rebuilt from it.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal)

## Further reading

- https://openvoynich.com/lab/glyph-atlas
