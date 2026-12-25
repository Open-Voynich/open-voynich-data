# Glyph pair statistics

Every pair of neighbouring glyphs inside words, with observed and expected counts.

**What it is for.** Which glyphs follow each other inside a word, compared with chance.

- **Dataset id:** `glyph-transitions`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 1,255
- **Coverage:** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [glyph-transitions.csv](glyph-transitions.csv) | 1,255 | 133 kB | glyph-transitions: 9 columns |
| [glyph-transitions.json](glyph-transitions.json) | 1,255 | 271 kB | glyph-transitions: 9 columns |

## Data dictionary

### glyph-transitions

One record for each `transliteration` and `first` and `second`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `first` | string |  | First glyph in EVA. A code such as @152; is a rare sign of extended EVA. |
| `second` | string |  | Second glyph in EVA. A code such as @152; is a rare sign of extended EVA. |
| `observed` | integer | at least 1 | Number of times the pair occurs. |
| `expected` | number | at least 0 | Count expected if both places were independent. |
| `ratio` | number | at least 0 | Observed divided by expected. 1 means no association. |
| `pmi` | number |  | Pointwise mutual information in bits, log2 of the ratio. |
| `next_share` | number | 0 to 1 | Share of pairs with this first glyph that continue with the second. |
| `previous_share` | number | 0 to 1 | Share of pairs with this second glyph that begin with the first. |

## Method

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out. Expected counts assume that both places are independent: row total times column total, divided by all pairs. Pairs that never occur are not listed.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Two transliterations of one page are two readings of one text, not two samples. Never add them up.
- Ratio and PMI are unstable when the expected count is small.
- A pair is a statistical association between neighbours, not a grammatical or phonetic relation.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal)

## Further reading

- https://openvoynich.com/lab/glyph-atlas
