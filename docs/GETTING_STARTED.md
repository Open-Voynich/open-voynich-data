# Getting started

1. Choose a dataset in the [README](../README.md) and open its folder.
2. Read the README there. It says what one record is, what each column means and what the data cannot show.
3. Open the CSV file.

## Format

- CSV files are UTF-8 with a comma between the values and one line for the names of the columns. A value with a comma or a quote
  stands in double quotes.
- An empty field means that there is no value. It never means zero.
- Shares are between 0 and 1.
- The JSON file next to a CSV file holds the same records. Files that end in `-complete.json` hold results that do not fit in a table.

## In a spreadsheet

Import the file (in Excel: Data, From Text/CSV) with UTF-8 and set the columns `glyph`, `word`, `from`, `to` and `page` to text.
Opened with a double click, a spreadsheet can take a glyph code such as `@152;` for a formula.

## In Python

```python
import csv

with open("glyphs/glyph-frequencies/glyph-frequencies.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
print(len(rows), rows[0])
```

[examples/read_data.py](../examples/read_data.py) checks the download and lists every table. It needs Python 3.9 and nothing else.

## In R

```r
data <- read.csv("glyphs/glyph-frequencies/glyph-frequencies.csv", encoding = "UTF-8", na.strings = "")
```

## Is my download complete?

```sh
shasum -a 256 -c checksums.sha256
```
