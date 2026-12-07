# Atharvaveda

The [Atharvaveda API](https://vedicscriptures.github.io/atharvaveda/) serves the Sanskrit Wikisource transcription of the **Shaunaka Samhita** in accented Devanagari. This revision contains 20 kandas, 731 suktas and 5,933 mantra records.

| GET endpoint | Response |
| --- | --- |
| [/atharvaveda/](https://vedicscriptures.github.io/atharvaveda/) | Available editions |
| [/atharvaveda/shaunaka/](https://vedicscriptures.github.io/atharvaveda/shaunaka/) | Kanda index and counts |
| [/atharvaveda/shaunaka/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/) | A complete kanda, including its suktas and mantras |
| [/atharvaveda/shaunaka/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/) | A sukta with its mantras in order |
| [/atharvaveda/shaunaka/1/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/1/) | An individual mantra and its reference |

The [Kaggle dataset](https://www.kaggle.com/datasets/ptprashanttripathi/atharvaveda-api-database) distributes the same chapter JSON for offline use.

## Source and license

Every numbered mantra has an `iast` transliteration of the accented Sanskrit. The four mantras in 1.1 also have `translations.hi` and `translations.en`. The Hindi field transcribes the printed *bhāṣārtha* of the first hymn in Kshemkarandas Trivedi’s *Atharvaveda Bhashyam*, kanda 1 (1912, printed pp. 1–6) and the English field transcribes William Dwight Whitney’s *Atharva-Veda Saṃhitā*, edited by Charles Rockwell Lanman (1905, vol. I, printed pp. 1–2). The translations are public-domain historical texts. Transcription joins print lines and normalizes spacing and punctuation. Trivedi’s Sanskrit word glosses and alternative interpretations are included. The two translations reflect their respective authors’ readings. [Trivedi scan](https://archive.org/details/AtharvaVedaBhashyamTrivediKshemakarandas) · [Whitney–Lanman scan](https://archive.org/details/atharvavedasamhi01whituoft)

The Sanskrit text is credited to Sanskrit Wikisource contributors and redistributed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). The [accented transcription, revision 339066](https://sa.wikisource.org/w/index.php?oldid=339066), supplies the text and hymn headings. The [Atharvaveda catalogue](https://sa.wikisource.org/w/index.php?oldid=323811) identifies the Shaunaka recension.

## Numbering

The URL ends in the mantra’s one-based reading position within its sukta. The JSON field `number` holds that position and `printed_number` holds the terminal number in the transcription. For example, the [second consecutive reading labelled 22 in 20.96](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/23/) has `number: 23` and `printed_number: 22`.

A `null` printed number marks an unnumbered stanza. This applies to 6.56.1, 15.16.2 and the 313 stanzas of kanda 11. The kanda 11 stanza counts also follow the [separately numbered chapter, revision 125018](https://sa.wikisource.org/w/index.php?oldid=125018). Some kanda 11 headings include an alternate sukta number, recorded in `alternate_sukta`. Kanda 15 subdivisions appear in `source_section` when the source gives a colon-separated heading.

The import removes ancillary numbering and typesetting labels and moves terminal numbers into metadata. It retains the source wording, accents, punctuation before the number and line breaks within each mantra.

## Reproduce the data

Run `python3 scripts/import_atharvaveda.py` with Python 3.9 or later and an internet connection. The importer checks the pinned source revision and its SHA-256 digest. It writes one JSON file per kanda in [editions/shaunaka/kandas](editions/shaunaka/kandas). The website reads these files during its Pages build.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../atharvaveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
