# Data dictionary

## Page statistics

### page-statistics

File: `manuscript/page-statistics/page-statistics.csv`. One record for each `transliteration` and `page`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `page` | string |  | Folio side in the notation of ZL 3b, such as f1r. Panels of a foldout count separately. |
| `position` | integer | at least 1 | Place in the order of the file, from 1. |
| `quire` | string, may be empty |  | Quire letter, A to T without P and R. A is quire 1. |
| `section` | string, may be empty | one of `H`, `P`, `B`, `A`, `C`, `Z`, `S`, `T` | Section by illustration: H herbal, P pharmaceutical, B biological, A astronomical, C cosmological, Z zodiac, S stars, T text only. |
| `currier_language` | string, may be empty | one of `A`, `B` | Currier language, A or B. Empty if not classified. |
| `scribe` | string, may be empty | one of `1`, `2`, `3`, `4`, `5`, `@` | Scribe after Davis (2020), 1 to 5. @ means more than one. Empty if not classified. |
| `lines` | integer | at least 0 | Lines, labels and rings of body text. |
| `words` | integer | at least 0 | Words with every glyph legible. |
| `incomplete_words` | integer | at least 0 | Words with an illegible glyph. They are not in words. |
| `glyphs` | integer | at least 0 | Counted glyphs. |
| `illegible_glyphs` | integer | at least 0 | Illegible glyphs. They are not in glyphs. |
| `word_types` | integer | at least 0 | Different complete words on the page. |
| `glyph_types` | integer | at least 0 | Different glyphs on the page. |
| `entropy` | number, may be empty | at least 0 | Entropy of the glyphs of the page in bits per glyph. Empty without text. |

## Text statistics by scribe and language

### scribe-pages

File: `manuscript/scribe-statistics/scribe-pages.csv`. One record for each `page`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `page` | string |  | Folio side in the notation of ZL 3b, such as f1r. Panels of a foldout count separately. |
| `sheet` | string, may be empty |  | Sheet of parchment: quire letter and number of the bifolium. |
| `section` | string, may be empty |  | Section by illustration, as in page-statistics. |
| `currier_language` | string, may be empty | one of `A`, `B` | Currier language, A or B. |
| `scribe` | string, may be empty |  | Scribe after Davis (2020). @ means more than one. |
| `currier_hand` | string, may be empty |  | Hand after Currier, where given. |
| `words` | integer | at least 0 | Paragraph words of the page. |
| `guess` | string, may be empty | one of `1`, `2`, `3` | Scribe 1, 2 or 3 as guessed by the program. Empty if the page was not tested. |

### scribe-tests

File: `manuscript/scribe-statistics/scribe-tests.csv`. One record for each `test`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `test` | string |  | three: Scribes 1, 2, 3. herbal12, herbal25, herbal23: two scribes on plant pages. second, first: two subjects of Scribe 2 or 1. |
| `score` | number, may be empty | 0 to 1 | Mean share of right answers per class. Empty if it cannot be estimated. |
| `control_low` | number, may be empty | 0 to 1 | Lower end of the range of 95% of the controls. |
| `control_high` | number, may be empty | 0 to 1 | Upper end of the range of 95% of the controls. |
| `controls` | integer, may be empty | at least 0 | Number of controls. |
| `reached` | integer, may be empty | at least 0 | Controls that reach the score. |
| `p` | number, may be empty | 0 to 1 | Share of controls that reach the score, with the usual correction for sampled controls. |

## Word frequency statistics

### word-frequencies

File: `linguistics/word-frequencies/word-frequencies.csv`. One record for each `transliteration` and `word`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `word` | string |  | Transcribed word in EVA. |
| `count` | integer | at least 1 | Number of occurrences. |
| `length` | integer | at least 1 | Length in glyphs. |
| `pages` | integer | at least 1 | Folio sides with this word. |

## Line statistics

### line-statistics

File: `linguistics/line-statistics/line-statistics.csv`. One record for each `transliteration` and `page` and `line`.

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

## Statistics of generated and real texts

### text-measures

File: `linguistics/generated-text-statistics/text-measures.csv`. One record for each `text`.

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

File: `linguistics/generated-text-statistics/word-length-distribution.csv`. One record for each `text` and `length`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: first 10,000 words of body text in Currier A and B. latin, italian, english, finnish: Caesar, Dante, Genesis (King James), Kalevala. timm: text published by Timm with his own generator. The others are generated. |
| `length` | integer | 1 to 14 | Word length in characters. 14 stands for 14 or more. |
| `share` | number | 0 to 1 | Share of words with this length. |

## Position statistics of signs and words

### rightwardness

File: `linguistics/position-statistics/rightwardness.csv`. One record for each `pair` and `group`.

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

File: `linguistics/position-statistics/word-breaks.csv`. One record for each `text` and `last` and `first`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string | one of `voynich`, `voynichA`, `voynichB` | voynich: all paragraphs. voynichA and voynichB: Currier A and B. |
| `last` | string |  | Last sign of a word. |
| `first` | string |  | First sign of the next word on the line. |
| `count` | integer | at least 0 | Number of such pairs. The ten most common last and twelve most common first signs are listed. |

### break-deviation

File: `linguistics/position-statistics/break-deviation.csv`. One record for each `text`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | Voynich text or a text for comparison. |
| `pairs` | integer | at least 0 | Pairs of neighbouring words. |
| `deviation` | number | 0 to 100 | Deviation from independence in percent, on all pairs. |
| `deviation_9000` | number | 0 to 100 | The same on 9,000 pairs. Use this to compare texts. |
| `chance_9000` | number | 0 to 100 | Mean deviation after shuffling, on 9,000 pairs. |

### word-length-by-place

File: `linguistics/position-statistics/word-length-by-place.csv`. One record for each `place`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `place` | string | one of `middle`, `top`, `first`, `last`, `before`, `after` | middle: inside the line. top: first line. first, last: start and end of a line. before, after: next to a drawing. |
| `words` | integer | at least 0 | Words in the group. Each word is in one group only. |
| `mean_length` | number | at least 0 | Mean length in signs. |

## Word group statistics

### page-groups

File: `linguistics/word-group-statistics/page-groups.csv`. One record for each `page`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `page` | string |  | Folio side in the notation of ZL 3b, such as f1r. Panels of a foldout count separately. |
| `words` | integer | at least 40 | Paragraph words that were used. |
| `group` | integer | 1 to 6 | Group from 1 to 6. The numbers have no order. |

### group-words

File: `linguistics/word-group-statistics/group-words.csv`. One record for each `group` and `rank`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `group` | integer | 1 to 6 | Group from 1 to 6. |
| `rank` | integer | at least 1 | Place by weight in the group. |
| `word` | string |  | Word in EVA. |

### label-agreement

File: `linguistics/word-group-statistics/label-agreement.csv`. One record for each `label`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `label` | string | one of `section`, `hand`, `language`, `both` | Published label: section, hand, language, or both (section and hand together). |
| `agreement` | number | -1 to 1 | Mean adjusted Rand index over ten starts. 1 is identical, 0 is chance. |
| `lowest` | number | -1 to 1 | Lowest of the ten starts. |
| `highest` | number | -1 to 1 | Highest of the ten starts. |
| `chance_95` | number | -1 to 1 | 95th percentile after exchanging labels between sheets. |
| `chance_highest` | number | -1 to 1 | Highest value after exchanging labels. |

### information-curves

File: `linguistics/word-group-statistics/information-curves.csv`. One record for each `text` and `parts`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynich, latin, english, italian and timm: 10,406 words each. voynichWhole: all 34,780 words. |
| `parts` | integer | at least 2 | Number of equal parts of the text. |
| `bits_per_word` | number |  | Information of words about the part they stand in, above chance. |

## Word frequencies, hidden states and word networks

### text-vocabulary

File: `linguistics/computing-statistics/text-vocabulary.csv`. One record for each `text`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `words` | integer | at least 0 | Length of the text in words. |
| `word_types` | integer | at least 0 | Different words. |
| `once` | integer | at least 0 | Words that occur once. |

### word-ranks

File: `linguistics/computing-statistics/word-ranks.csv`. One record for each `text` and `rank`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `rank` | integer | at least 1 | Place of the word by frequency. |
| `share` | number, may be empty | 0 to 1 | Share of all words. Empty if there is no such rank. |

### frequent-words

File: `linguistics/computing-statistics/frequent-words.csv`. One record for each `text` and `rank`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `rank` | integer | 1 to 10 | Place by frequency, 1 to 10. |
| `word` | string |  | The word. Voynich words are in EVA. |
| `share` | number | 0 to 1 | Share of all words. |

### letter-shares

File: `linguistics/computing-statistics/letter-shares.csv`. One record for each `text` and `letter`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `text` | string |  | voynichA and voynichB: body text in Currier A and B. latin, italian, english: Caesar, Dante, Genesis (King James). |
| `letter` | string |  | Letter. Letters of EVA for Voynich text. |
| `share` | number | 0 to 1 | Share of all letters. The 26 most common are listed. |

### hidden-state-symbols

File: `linguistics/computing-statistics/hidden-state-symbols.csv`. One record for each `model` and `symbol`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `model` | string | one of `latin`, `eva`, `joined` | latin: Latin letters. eva: Voynich B in EVA. joined: the same with benches, benched gallows and i-strokes as one symbol. |
| `symbol` | string |  | Symbol. "space" is the space between words. |
| `share` | number | 0 to 1 | Share of the text. |
| `first_state` | number | 0 to 1 | Share of its occurrences that the first state writes. The first state is the one that writes the letter a. |

### network-words

File: `linguistics/computing-statistics/network-words.csv`. One record for each `word`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `word` | string |  | Word in EVA. |
| `count` | integer | at least 1 | Occurrences on the pages used. |
| `currier_language` | string, may be empty | one of `A`, `B` | A or B if the word is more than twice as frequent there. Otherwise empty. |
| `group_next` | integer, may be empty | at least 1 | Group in the network of neighbours. Empty without a link. |
| `group_page` | integer, may be empty | at least 1 | Group in the network of pages. Empty without a link. |

### network-links

File: `linguistics/computing-statistics/network-links.csv`. One record for each `network` and `first` and `second`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `network` | string | one of `next`, `page` | next: words that stand side by side on a line. page: words that are frequent on the same pages. |
| `first` | string |  | One word of the pair. |
| `second` | string |  | The other word. The pair has no direction. |
| `value` | number |  | next: number of times side by side. page: correlation of the shares over the pages. |
| `chance` | number |  | Mean of the same value in 200 shuffled texts. |

## Glyph frequency statistics

### glyph-frequencies

File: `glyphs/glyph-frequencies/glyph-frequencies.csv`. One record for each `transliteration` and `glyph`.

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

## Glyph positions in the word

### glyph-positions

File: `glyphs/glyph-positions/glyph-positions.csv`. One record for each `transliteration` and `glyph`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `transliteration` | string | one of `zl`, `it` | Transliteration that was counted: zl (Zandbergen and Landini, ZL 3b) or it (Takahashi, IT 2a). |
| `glyph` | string |  | Glyph in EVA. A code such as @152; is a rare sign of extended EVA. |
| `total` | integer | at least 1 | All counted cases. Equal to count in glyph-frequencies. |
| `initial` | integer | at least 0 | First glyph of a word of two or more. |
| `medial` | integer | at least 0 | Neither first nor last. |
| `final` | integer | at least 0 | Last glyph of a word of two or more. |
| `single` | integer | at least 0 | The only glyph of a word. |

## Glyph pair statistics

### glyph-transitions

File: `glyphs/glyph-transitions/glyph-transitions.csv`. One record for each `transliteration` and `first` and `second`.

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

## Summaries of the research topics

### research-summaries

File: `research/research-summaries/research-summaries.csv`. One record for each `topic`.

| Column | Type | Values | Meaning |
| --- | --- | --- | --- |
| `topic` | string |  | Id of the topic, also in its address. |
| `title_en` | string |  | Title in English. |
| `summary_en` | string |  | One sentence on the topic. |
| `question_en` | string |  | Research question. |
| `category` | string | one of `language`, `writing`, `illustrations`, `history` | Subject. |
| `evidence` | string |  | What the topic rests on, joined with "; ": synthesis, hypothesis, reproduction, experiment. |
| `url` | string |  | Page of the topic. |
