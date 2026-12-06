# Atharvaveda

The [Atharvaveda API](https://vedicscriptures.github.io/atharvaveda/) serves the Sanskrit Wikisource transcription of the **Shaunaka Samhita** in accented Devanagari. This revision contains 20 kandas, 731 suktas and 5,933 mantra records.

| GET endpoint | Response |
| --- | --- |
| [/atharvaveda/](https://vedicscriptures.github.io/atharvaveda/) | Available editions |
| [/atharvaveda/shaunaka/](https://vedicscriptures.github.io/atharvaveda/shaunaka/) | Kanda index, counts, source and license |
| [/atharvaveda/shaunaka/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/) | A complete kanda, including its suktas and mantras |
| [/atharvaveda/shaunaka/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/) | An ordered sukta with its source |
| [/atharvaveda/shaunaka/1/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/1/) | An individual mantra and its reference |

The [Kaggle dataset](https://www.kaggle.com/datasets/ptprashanttripathi/atharvaveda-api-database) distributes the same chapter JSON for offline use.

## Source and license

The Sanskrit text is credited to Sanskrit Wikisource contributors and redistributed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). The [accented transcription, revision 339066](https://sa.wikisource.org/w/index.php?oldid=339066), supplies the text and hymn headings. The [Atharvaveda catalogue](https://sa.wikisource.org/w/index.php?oldid=323811) identifies the Shaunaka recension. Each API text response links to the source and license.

## Numbering

The URL ends in the mantra’s one-based reading position within its sukta. The JSON field `number` holds that position and `printed_number` holds the terminal number in the transcription. For example, the [second consecutive reading labelled 22 in 20.96](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/23/) has `number: 23` and `printed_number: 22`.

A `null` printed number marks an unnumbered stanza. This applies to 6.56.1, 15.16.2 and the 313 stanzas of kanda 11. The kanda 11 stanza counts also follow the [separately numbered chapter, revision 125018](https://sa.wikisource.org/w/index.php?oldid=125018). Some kanda 11 headings include an alternate sukta number, recorded in `alternate_sukta`. Kanda 15 subdivisions appear in `source_section` when the source gives a colon-separated heading.

The import removes ancillary numbering and typesetting labels and moves terminal numbers into metadata. It retains the source wording, accents, punctuation before the number and line breaks within each mantra.

## Reproduce the data

Run `python3 scripts/import_atharvaveda.py` with Python 3.9 or later and an internet connection. The importer checks the pinned source revision and its SHA-256 digest. It writes one JSON file per kanda in [editions/shaunaka/kandas](editions/shaunaka/kandas). The website reads these files during its Pages build.
