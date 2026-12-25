# Use with AI models

These files work with ChatGPT, Claude, Gemini and models on your own computer. A language model can explain a table and write a
program for it. It is unreliable when it counts, adds or remembers rows by itself.

## What to give the model

1. `README.md`, `docs/DATA_DICTIONARY.md` and `docs/LIMITATIONS.md`, always.
2. Only the tables that your question needs. Use the CSV files, which are shorter than JSON.
3. For a table with thousands of rows, a tool that runs code. If the model cannot run code, let it write a program and run the
   program yourself.

| Tool | How |
| --- | --- |
| ChatGPT, Claude, Gemini | Attach the files to a chat or a project, and ask it to calculate with code |
| Models on your own computer | Many have a short context. Give the README of one dataset and the first rows, and run the code yourself |
| Programs and agents | Begin with `catalog.json`. It lists every file with its size, checksum and schema |

## A prompt to start with

```text
You work with open data on the Voynich Manuscript. The text has not been deciphered.
Rules:
- Use only the attached files. If they do not answer the question, say so.
- Calculate every number with code and show the code. Name the file and the columns.
- Keep three things apart: what the data show, what is a hypothesis, and what a publication has found.
- Do not translate the text and do not guess what a word means.
- The transliterations zl and it are two readings of the same pages. Never add them up.
- Name the limits from LIMITATIONS.md that matter for the answer.
Question: ...
```

## Observation, hypothesis, finding

| Kind | Example | In this collection |
| --- | --- | --- |
| Observation | A count, with the rule by which it was counted | The tables |
| Result of a test | A measure with a comparison by chance | Tables with columns such as `shuffled` or `p`, explained in the data dictionary |
| Hypothesis | "The text is a cipher" | Not included as data. A summary only names the question |
| Finding | A claim in a publication, with its evidence | Look in the cited work, not here |

An answer of a model is none of these. Treat it as an idea that has to be checked.

## So that others can repeat it

Write down the version of the data, the files, the model with its version and the date, the complete prompt, and the code. Run the
code again yourself. Do not cite a model as a source, cite the data and your program.
