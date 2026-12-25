# Position statistics of signs and words

How far right in the line words with certain signs stand, how words meet at the space, and word length by place.

**What it is for.** Test claims that signs and words prefer places in the line and paragraph.

- **Dataset id:** `position-statistics`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 407
- **Coverage:** Paragraph text of ZL 3b. Groups with fewer than 50 words on one side are left out.
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [rightwardness.csv](rightwardness.csv) | 33 | 2.3 kB | rightwardness: 10 columns |
| [rightwardness.json](rightwardness.json) | 33 | 6.6 kB | rightwardness: 10 columns |
| [word-breaks.csv](word-breaks.csv) | 360 | 5.8 kB | word-breaks: 4 columns |
| [word-breaks.json](word-breaks.json) | 360 | 19.8 kB | word-breaks: 4 columns |
| [break-deviation.csv](break-deviation.csv) | 8 | 322 B | break-deviation: 5 columns |
| [break-deviation.json](break-deviation.json) | 8 | 781 B | break-deviation: 5 columns |
| [word-length-by-place.csv](word-length-by-place.csv) | 6 | 123 B | word-length-by-place: 3 columns |
| [word-length-by-place.json](word-length-by-place.json) | 6 | 312 B | word-length-by-place: 3 columns |
| [position-statistics-complete.json](position-statistics-complete.json) |  | 10.0 kB | All results of the experiment. |

## Data dictionary

### rightwardness

One record for each `pair` and `group`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `pair` | string |  | The two signs that are exchanged, such as sh-ch. |
| `group` | string |  | all, or a section, scribe (hand) or Currier language. |
| `words_first` | integer | at least 0 | Words with the first sign. |
| `words_second` | integer | at least 0 | Words with the second sign. |
| `mean_first` | number | 0 to 1 | Mean place of words with the first sign. |
| `mean_second` | number | 0 to 1 | Mean place of words with the second sign. |
| `difference` | number |  | Second mean minus first mean. |
| `interval_low` | number, may be empty |  | Lower end of the 95% interval from draws of sheets. |
| `interval_high` | number, may be empty |  | Upper end of the 95% interval from draws of sheets. |
| `sheets` | integer, may be empty | at least 0 | Sheets of parchment in the group. |

### word-breaks

One record for each `text` and `last` and `first`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string | one of `voynich`, `voynichA`, `voynichB` | voynich: all paragraphs. voynichA and voynichB: Currier A and B. |
| `last` | string |  | Last sign of a word. |
| `first` | string |  | First sign of the next word on the line. |
| `count` | integer | at least 0 | Number of such pairs. The ten most common last and twelve most common first signs are listed. |

### break-deviation

One record for each `text`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | Voynich text or a text for comparison. |
| `pairs` | integer | at least 0 | Pairs of neighbouring words. |
| `deviation` | number | 0 to 100 | Deviation from independence in percent, on all pairs. |
| `deviation_9000` | number | 0 to 100 | The same on 9,000 pairs. Use this to compare texts. |
| `chance_9000` | number | 0 to 100 | Mean deviation after shuffling, on 9,000 pairs. |

### word-length-by-place

One record for each `place`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `place` | string | one of `middle`, `top`, `first`, `last`, `before`, `after` | middle: inside the line. top: first line. first, last: start and end of a line. before, after: next to a drawing. |
| `words` | integer | at least 0 | Words in the group. Each word is in one group only. |
| `mean_length` | number | at least 0 | Mean length in signs. |

## Method

Paragraph text of ZL 3b. Rightwardness runs from 0 at the start of a line to 1 at its end and compares words that differ in one sign only. Intervals come from 4,000 draws of whole sheets of parchment, because pages of one sheet are not independent. Deviation is half the sum of absolute differences between observed and expected pairs, in percent.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Section, Currier language and scribe overlap strongly. A difference between two sections may come from any of them.
- The analysis is exploratory work of Open Voynich and has not been peer reviewed.
- Values are rounded to five significant digits, as in the published figures of the topic.
- Some groups have only 3 to 8 sheets, so their intervals are probably too narrow.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011)

## Further reading

- https://openvoynich.com/discoveries/hidden-rules-of-writing
