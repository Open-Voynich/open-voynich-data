# Glyph positions in the word

How often each glyph is the first, a middle, the last or the only glyph of a word.

**What it is for.** Where in a word each glyph stands. Many glyphs have a strong preference.

- **Dataset id:** `glyph-positions`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 239
- **Coverage:** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [glyph-positions.csv](glyph-positions.csv) | 239 | 5.0 kB | glyph-positions: 7 columns |
| [glyph-positions.json](glyph-positions.json) | 239 | 23.3 kB | glyph-positions: 7 columns |

## Data dictionary

### glyph-positions

One record for each `transliteration` and `glyph`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `glyph` | string |  | Glyph in EVA. A code such as @152; is a rare sign of extended EVA. |
| `total` | integer | at least 1 | All counted cases. Equal to count in glyph-frequencies. |
| `initial` | integer | at least 0 | First glyph of a word of two or more. |
| `medial` | integer | at least 0 | Neither first nor last. |
| `final` | integer | at least 0 | Last glyph of a word of two or more. |
| `single` | integer | at least 0 | The only glyph of a word. |

## Method

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Two transliterations of one page are two readings of one text, not two samples. Never add them up.
- Word limits depend on spaces, which are often doubtful.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal)

## Further reading

- https://openvoynich.com/lab/glyph-atlas
