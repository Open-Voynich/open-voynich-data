# Methodology

The files are written by a program from the data that the website of Open Voynich shows. The same data give the same files, byte
for byte. Before a release the program checks every value against the schema, compares the CSV with the JSON files, looks for
missing and repeated records, and compares the number of records with the version before.

## Page statistics

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

**Coverage.** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal); [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011).

## Text statistics by scribe and language

Multinomial naive Bayes on groups of three characters. A whole sheet of parchment is held back at a time. The score is the mean share of right answers per class. Controls exchange the names between sheets.

**Coverage.** 227 folio sides. The program was tested on pages of Scribes 1 to 3 with at least 40 paragraph words.

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011).

## Word frequency statistics

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

**Coverage.** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal).

## Line statistics

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out. Here lines of special writing are kept and marked.

**Coverage.** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal).

## Statistics of generated and real texts

Every text has exactly 10,000 words. Generated texts use fixed seeds. The table gives the text of seed 1, and the ranges give the lowest and highest of ten seeds. The Naibbe cipher is a reproduction of its core rule. Table and grille and self-citation are simplified demonstrations.

**Coverage.** 14 texts, 7 real or published and 7 generated.

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [Project Gutenberg: Caesar (218), Dante (1012), King James Bible (10), Kalevala (7000)](https://www.gutenberg.org/); [Greshko, M. A. (2025). The Naibbe cipher. Cryptologia. Program under the MIT licence](https://doi.org/10.1080/01611194.2025.2566408) (MIT); [Timm, T. Self-citation text generator. Program and text under the MIT licence](https://github.com/TorstenTimm/SelfCitationTextgenerator) (MIT).

## Position statistics of signs and words

Paragraph text of ZL 3b. Rightwardness runs from 0 at the start of a line to 1 at its end and compares words that differ in one sign only. Intervals come from 4,000 draws of whole sheets of parchment, because pages of one sheet are not independent. Deviation is half the sum of absolute differences between observed and expected pairs, in percent.

**Coverage.** Paragraph text of ZL 3b. Groups with fewer than 50 words on one side are left out.

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011).

## Word group statistics

Pages with at least 40 paragraph words of ZL 3b. Words are weighted by TF-IDF and pages compared by cosine. Six groups come from non-negative matrix factorization with ten starts. Labels are tested by exchanging them between whole sheets, 999 times. Information curves follow Montemurro and Zanette (2013).

**Coverage.** 202 of 207 pages with paragraph text.

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [Davis, L. F. (2020). How many glyphs and how many scribes? Manuscript Studies 5(1). Scribe labels, as recorded in ZL 3b](https://doi.org/10.1353/mns.2020.0011); [Montemurro, M. A. and Zanette, D. H. (2013). Keywords and co-occurrence patterns in the Voynich manuscript. PLOS ONE 8(6)](https://doi.org/10.1371/journal.pone.0066344) (Creative Commons Attribution 4.0 International).

## Word frequencies, hidden states and word networks

Frequencies: the first 10,000 words of each text. Hidden states: the first 30,000 symbols, two states, best of six starts with fixed seeds. Networks: the 36 most common words of paragraph text. A link means that a pair is more than three standard deviations above 200 shuffled texts. At most the 44 strongest links are kept.

**Coverage.** Voynich text in Currier A and B, Latin, Italian and English. The networks use 202 pages with at least 40 paragraph words.

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [Project Gutenberg: Caesar (218), Dante (1012), King James Bible (10)](https://www.gutenberg.org/).

## Glyph frequency statistics

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

**Coverage.** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal).

## Glyph positions in the word

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out.

**Coverage.** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal).

## Glyph pair statistics

Counted by the engine of the Glyph Atlas with its default settings. The units ch, sh, cth, ckh, cph and cfh are one glyph each. A doubtful space divides words. An uncertain reading counts as its first alternative. Illegible glyphs are never counted. Special writing, such as month names, key-like sequences and marginalia, is left out. Expected counts assume that both places are independent: row total times column total, divided by all pairs. Pairs that never occur are not listed.

**Coverage.** Body text of ZL (226 folio sides) and IT (225 folio sides, without fRos and f116v).

**Sources.** [ZL 3b, transliteration by René Zandbergen and Gabriel Landini](https://www.voynich.nu/data/ZL3b-n.txt) (Creative Commons Zero 1.0 Universal); [IT 2a, transliteration by Takeshi Takahashi, file by René Zandbergen](https://www.voynich.nu/data/IT2a-n.txt) (Creative Commons Zero 1.0 Universal).

## Summaries of the research topics

Written by the project. The complete text with its sources is on the page of each topic.

**Coverage.** 10 of 11 topics. The topic on the page order presents hypotheses of others and is left out.

**Sources.** Written by Open Voynich.
