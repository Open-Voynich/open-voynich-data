# Open Voynich Data

[Official website](https://openvoynich.com) · [Open Data Portal](https://openvoynich.com/data) · [GitHub Releases](https://github.com/Open-Voynich/open-voynich-data/releases)

Open data on the Voynich Manuscript (Beinecke MS 408) by Open Voynich: statistics of its writing, results of tests, and references. Every number can be traced to a source and a method.

The data describe the manuscript. They do not decipher it, and they do not show that the text has a meaning.

The programs, the calculations and the texts were made with AI assistance. Nobody has checked every record, and nothing here is
peer reviewed. See [how AI was used](docs/AI_ASSISTANCE.md).

## About the Open Voynich Project

These data are part of [Open Voynich](https://openvoynich.com), an independent and open research platform for the Voynich Manuscript.

**Our mission.** We hope AI and many people working together can move the decipherment of the Voynich manuscript forward. We gather the
evidence in one place, link it to its sources and keep open questions visible, so anyone can check it and build on it.

On the website you can use:

- [Manuscript reader](https://openvoynich.com/manuscript): the pages of the manuscript in the scans of Yale, with the published works that discuss each page
- [Research topics](https://openvoynich.com/discoveries): questions about the manuscript, followed through the literature with sources and limits
- [Research library](https://openvoynich.com/library): publications, researchers, historical documents and claims, each with its source
- [Research Lab](https://openvoynich.com/lab): glyph and word statistics, and scans beside transliterated text
- [Knowledge Graph](https://openvoynich.com/graph): connections between pages, publications, researchers and evidence
- [Open Data Portal](https://openvoynich.com/data): search, preview and download the datasets of this repository

## Datasets

| Dataset | Records | Licence |
| --- | --- | --- |
| [Page statistics](manuscript/page-statistics/README.md) | 452 | CC-BY-4.0 |
| [Text statistics by scribe and language](manuscript/scribe-statistics/README.md) | 233 | CC-BY-4.0 |
| [Word frequency statistics](linguistics/word-frequencies/README.md) | 16,245 | CC-BY-4.0 |
| [Line statistics](linguistics/line-statistics/README.md) | 10,600 | CC-BY-4.0 |
| [Statistics of generated and real texts](linguistics/generated-text-statistics/README.md) | 210 | CC-BY-4.0 |
| [Position statistics of signs and words](linguistics/position-statistics/README.md) | 407 | CC-BY-4.0 |
| [Word group statistics](linguistics/word-group-statistics/README.md) | 368 | CC-BY-4.0 |
| [Word frequencies, hidden states and word networks](linguistics/computing-statistics/README.md) | 458 | CC-BY-4.0 |
| [Glyph frequency statistics](glyphs/glyph-frequencies/README.md) | 239 | CC-BY-4.0 |
| [Glyph positions in the word](glyphs/glyph-positions/README.md) | 239 | CC-BY-4.0 |
| [Glyph pair statistics](glyphs/glyph-transitions/README.md) | 1,255 | CC-BY-4.0 |
| [Summaries of the research topics](research/research-summaries/README.md) | 10 | CC-BY-4.0 |

Every folder has the data as CSV and JSON and a README with the data dictionary, the method and the limits.

## Start here

- [Getting started](docs/GETTING_STARTED.md): open the files in a spreadsheet, Python or R
- [Data dictionary](docs/DATA_DICTIONARY.md): every column of every table
- [Methodology](docs/METHODOLOGY.md) and [limits](docs/LIMITATIONS.md): read this before you draw a conclusion
- [Relationships](docs/RELATIONSHIPS.md): how the tables fit together
- [How AI was used](docs/AI_ASSISTANCE.md) in the making of these data
- [Use with AI models](docs/USING_WITH_AI.md)
- [Versions](docs/VERSIONING.md): what a version number promises
- [Report a mistake](docs/REPORTING_ISSUES.md)

`catalog.json` describes every dataset for programs, `schemas/` holds a JSON Schema for the catalog and for every data file, and
`checksums.sha256` lets you check that a download is complete.

## Cite

See [CITATION.cff](CITATION.cff). Name the version that you used, because later versions can differ.

## Licence

[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). See [LICENSE.md](LICENSE.md) for the terms and for the sources that we thank.

No image of the manuscript is included. The scans are at Yale and have their own terms:
<https://collections.library.yale.edu/catalog/2002046>.

Open Voynich is an independent project. It is not connected with Yale University or the Beinecke Library, which holds the manuscript (Beinecke MS 408), and nothing here is endorsed by them.
