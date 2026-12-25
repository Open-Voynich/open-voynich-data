# Statistics of generated and real texts

Eleven measures of 14 texts of 10,000 words: Voynich text, natural languages, a cipher and generated texts.

**What it is for.** Compare the Voynich text with languages, a cipher and mechanical text on equal terms.

- **Dataset id:** `generated-text-statistics`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 210
- **Coverage:** 14 texts, 7 real or published and 7 generated.
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [text-measures.csv](text-measures.csv) | 14 | 1.8 kB | text-measures: 16 columns |
| [text-measures.json](text-measures.json) | 14 | 4.3 kB | text-measures: 16 columns |
| [word-length-distribution.csv](word-length-distribution.csv) | 196 | 3.6 kB | word-length-distribution: 3 columns |
| [word-length-distribution.json](word-length-distribution.json) | 196 | 9.2 kB | word-length-distribution: 3 columns |
| [generated-text-statistics-complete.json](generated-text-statistics-complete.json) |  | 7.2 kB | All results of the experiment, with the ranges of ten seeds and the repetition counts. |

## Data dictionary

### text-measures

One record for each `text`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: first 10,000 words of body text in Currier A and B. latin, italian, english, finnish: Caesar, Dante, Genesis (King James), Kalevala. timm: text published by Timm with his own generator. The others are generated. |
| `kind` | string | one of `sample`, `generated` | sample: a real or published text. generated: made by a program of this project. |
| `made_from` | string, may be empty |  | Text that the generator started from. Empty for samples. |
| `words` | integer | at least 0 | Length of the text in words. |
| `word_types` | integer | at least 0 | Different words. |
| `h1` | number | at least 0 | Entropy of single characters in bits, with the space as a character. |
| `h2` | number | at least 0 | Entropy of a character when the one before it is known, in bits. |
| `mean_length` | number | at least 0 | Mean length of words in characters. |
| `sd_length` | number | at least 0 | Standard deviation of word length. |
| `mattr` | number | 0 to 1 | Share of different words in a moving window of 500 words. |
| `once_share` | number | 0 to 1 | Share of word types that occur once. |
| `repeat_share` | number | 0 to 1 | Share of neighbouring words that are identical. |
| `similar_share` | number | 0 to 1 | Share of neighbouring words that differ by one character. |
| `boundary_information` | number |  | Mutual information across the space in bits, minus the mean of 20 shuffles. Can fall below zero by chance. |
| `drift` | number |  | Similarity of neighbouring blocks of 500 words minus that of distant blocks. |
| `line_start` | number, may be empty |  | Divergence between first signs at line starts and elsewhere, minus 20 shuffles. Empty for texts without lines. |

### word-length-distribution

One record for each `text` and `length`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: first 10,000 words of body text in Currier A and B. latin, italian, english, finnish: Caesar, Dante, Genesis (King James), Kalevala. timm: text published by Timm with his own generator. The others are generated. |
| `length` | integer | 1 to 14 | Word length in characters. 14 stands for 14 or more. |
| `share` | number | 0 to 1 | Share of words with this length. |

## Method

Every text has exactly 10,000 words. Generated texts use fixed seeds. The table gives the text of seed 1, and the ranges give the lowest and highest of ten seeds. The Naibbe cipher is a reproduction of its core rule. Table and grille and self-citation are simplified demonstrations.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- The analysis is exploratory work of Open Voynich and has not been peer reviewed.
- Values are rounded to five significant digits, as in the published figures of the topic.
- Similar values do not show how the manuscript was made. The grille and self-citation texts come from our simplified versions, not from the published methods.
- Only four natural texts, two of them verse.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [Project Gutenberg: Caesar (218), Dante (1012), King James Bible (10), Kalevala (7000)](https://www.gutenberg.org/)
- [Greshko, M. A. (2025). The Naibbe cipher. Cryptologia. Program under the MIT licence](https://doi.org/10.1080/01611194.2025.2566408) (MIT)
- [Timm, T. Self-citation text generator. Program and text under the MIT licence](https://github.com/TorstenTimm/SelfCitationTextgenerator) (MIT)

## Further reading

- https://openvoynich.com/discoveries/language-cipher-or-gibberish
