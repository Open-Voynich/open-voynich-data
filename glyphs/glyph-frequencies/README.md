# Glyph frequency statistics

Count, share, rank and spread over pages of every glyph in two transliterations.

**What it is for.** How often each glyph occurs, for work on the writing system and as a baseline for models.

- **Dataset id:** `glyph-frequencies`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 239
- **Coverage:** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [glyph-frequencies.csv](glyph-frequencies.csv) | 239 | 19.6 kB | glyph-frequencies: 9 columns |
| [glyph-frequencies.json](glyph-frequencies.json) | 239 | 44.8 kB | glyph-frequencies: 9 columns |

## Data dictionary

### glyph-frequencies

One record for each `transliteration` and `glyph`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `glyph` | string |  | Glyph in EVA. A code such as @152; is a rare sign of extended EVA. |
| `count` | integer | at least 1 | Number of counted glyphs. |
| `share` | number | 0 to 1 | Count divided by all counted glyphs of the transliteration. |
| `per_1000` | number | at least 0 | Count per 1,000 counted glyphs. |
| `rank` | integer | at least 1 | Position by count. Ties are ordered by EVA code. |
| `cumulative_share` | number | 0 to 1 | Share of this glyph and all more frequent ones together. |
| `pages` | integer | at least 1 | Folio sides with this glyph. |
| `uncertain` | integer | at least 0 | Counts that come from an uncertain reading. IT marks none. |

## Method

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Two transliterations of one page are two readings of one text, not two samples. Never add them up.
- What counts as one glyph is a convention. Another division gives other numbers.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal)

## Further reading

- https://openvoynich.com/lab/glyph-atlas
