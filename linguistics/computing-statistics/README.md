# Word frequencies, hidden states and word networks

Word and letter frequencies of five texts, hidden Markov models with two states, and two networks of the most common words.

**What it is for.** Repeat three classic computer analyses of the Voynich text and see what each can show.

- **Dataset id:** `computing-statistics`
- **Version:** 1.0.0 (schema 1.0.0)
- **Records:** 458
- **Coverage:** Voynich text in Currier A and B, Latin, Italian and English. The networks use 202 pages with at least 40 paragraph words.
- **Licence:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Files

| File | Records | Size | Content |
| --- | --- | --- | --- |
| [text-vocabulary.csv](text-vocabulary.csv) | 5 | 146 B | text-vocabulary: 4 columns |
| [text-vocabulary.json](text-vocabulary.json) | 5 | 322 B | text-vocabulary: 4 columns |
| [word-ranks.csv](word-ranks.csv) | 100 | 1.8 kB | word-ranks: 3 columns |
| [word-ranks.json](word-ranks.json) | 100 | 4.5 kB | word-ranks: 3 columns |
| [frequent-words.csv](frequent-words.csv) | 50 | 1.1 kB | frequent-words: 4 columns |
| [frequent-words.json](frequent-words.json) | 50 | 2.9 kB | frequent-words: 4 columns |
| [letter-shares.csv](letter-shares.csv) | 116 | 2.2 kB | letter-shares: 3 columns |
| [letter-shares.json](letter-shares.json) | 116 | 5.8 kB | letter-shares: 3 columns |
| [hidden-state-symbols.csv](hidden-state-symbols.csv) | 63 | 1.3 kB | hidden-state-symbols: 4 columns |
| [hidden-state-symbols.json](hidden-state-symbols.json) | 63 | 4.2 kB | hidden-state-symbols: 4 columns |
| [network-words.csv](network-words.csv) | 36 | 556 B | network-words: 5 columns |
| [network-words.json](network-words.json) | 36 | 3.0 kB | network-words: 5 columns |
| [network-links.csv](network-links.csv) | 88 | 2.6 kB | network-links: 5 columns |
| [network-links.json](network-links.json) | 88 | 7.2 kB | network-links: 5 columns |
| [computing-statistics-complete.json](computing-statistics-complete.json) |  | 8.7 kB | All results, with the runs of each model and the positions of the drawings. |

## Data dictionary

### text-vocabulary

One record for each `text`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `words` | integer | at least 0 | Length of the text in words. |
| `word_types` | integer | at least 0 | Different words. |
| `once` | integer | at least 0 | Words that occur once. |

### word-ranks

One record for each `text` and `rank`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `rank` | integer | at least 1 | Place of the word by frequency. |
| `share` | number, may be empty | 0 to 1 | Share of all words. Empty if there is no such rank. |

### frequent-words

One record for each `text` and `rank`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `rank` | integer | 1 to 10 | Place by frequency, 1 to 10. |
| `word` | string |  | The word. Voynich words are in EVA. |
| `share` | number | 0 to 1 | Share of all words. |

### letter-shares

One record for each `text` and `letter`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `letter` | string |  | Letter. Letters of EVA for Voynich text. |
| `share` | number | 0 to 1 | Share of all letters. The 26 most common are listed. |

### hidden-state-symbols

One record for each `model` and `symbol`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `model` | string | one of `latin`, `eva`, `joined` | latin: Latin letters. eva: Voynich B in EVA. joined: the same with benches, benched gallows and i-strokes as one symbol. |
| `symbol` | string |  | Symbol. "space" is the space between words. |
| `share` | number | 0 to 1 | Share of the text. |
| `first_state` | number | 0 to 1 | Share of its occurrences that the first state writes. The first state is the one that writes the letter a. |

### network-words

One record for each `word`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `word` | string |  | Word in EVA. |
| `count` | integer | at least 1 | Occurrences on the pages used. |
| `currier_language` | string, may be empty | one of `A`, `B` | A or B if the word is more than twice as frequent there. Otherwise empty. |
| `group_next` | integer, may be empty | at least 1 | Group in the network of neighbours. Empty without a link. |
| `group_page` | integer, may be empty | at least 1 | Group in the network of pages. Empty without a link. |

### network-links

One record for each `network` and `first` and `second`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `network` | string | one of `next`, `page` | next: words that stand side by side on a line. page: words that are frequent on the same pages. |
| `first` | string |  | One word of the pair. |
| `second` | string |  | The other word. The pair has no direction. |
| `value` | number |  | next: number of times side by side. page: correlation of the shares over the pages. |
| `chance` | number |  | Mean of the same value in 200 shuffled texts. |

## Method

Frequencies: the first 10,000 words of each text. Hidden states: the first 30,000 symbols, two states, best of six starts with fixed seeds. Networks: the 36 most common words of paragraph text. A link means that a pair is more than three standard deviations above 200 shuffled texts. At most the 44 strongest links are kept.

## Limits

- The numbers describe a transliteration, which is an interpretation of the handwriting. They show nothing about meaning or language.
- Section, Currier language and scribe overlap strongly. A difference between two sections may come from any of them.
- The analysis is exploratory work of Open Voynich and has not been peer reviewed.
- Values are rounded to five significant digits, as in the published figures of the topic.
- Two hidden states are not vowels and consonants. The result depends on the alphabet of the transliteration.
- A link between two words is not a grammatical relation.

## Sources

- [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal)
- [Project Gutenberg: Caesar (218), Dante (1012), King James Bible (10)](https://www.gutenberg.org/)

## Further reading

- https://openvoynich.com/discoveries/computer-science
