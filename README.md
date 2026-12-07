<a href="https://vedicscriptures.github.io/docs/atharvaveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/atharvaveda.webp" alt="Flowering herbs beside a water bowl"></a>

# Atharvaveda API

The [Atharvaveda API](https://vedicscriptures.github.io/atharvaveda/) serves the Sanskrit Wikisource transcription of the **Shaunaka Samhita** in accented Devanagari. This revision contains 20 kandas, 731 suktas and 5,933 mantra records.

[Reader & API reference](https://vedicscriptures.github.io/docs/atharvaveda/) · [JSON index](https://vedicscriptures.github.io/atharvaveda/) · [Playground](https://vedicscriptures.github.io/?resource=atharvaveda/shaunaka/1/2/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/atharvaveda-api-database)

**Read kanda 1, sukta 2, mantra 1**

```sh
curl -fsSL https://vedicscriptures.github.io/atharvaveda/shaunaka/1/2/1/
```

| GET endpoint | Response |
| --- | --- |
| [/atharvaveda/](https://vedicscriptures.github.io/atharvaveda/) | Available editions |
| [/atharvaveda/shaunaka/](https://vedicscriptures.github.io/atharvaveda/shaunaka/) | Kanda index and counts |
| [/atharvaveda/shaunaka/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/) | A complete kanda, including its suktas and mantras |
| [/atharvaveda/shaunaka/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/) | A sukta with its mantras in order |
| [/atharvaveda/shaunaka/1/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/1/) | An individual mantra and its reference |

The [Kaggle dataset](https://www.kaggle.com/datasets/ptprashanttripathi/atharvaveda-api-database) distributes the same chapter JSON for offline use.

## Source and license

Every numbered mantra in this collection has an `iast` transliteration of its accented Sanskrit. All 360 mantras in kandas 1 and 2 (153 and 207 respectively) also have `translations.hi` and `translations.en`. Each field gives the named translator’s reading of the corresponding mantra.

**Hindi.** Kshemkarandas Trivedi, *Atharvaveda Bhashyam*, kanda 1 (1912), printed pp. 1–177, and kanda 2 (1913), printed pp. 179–381. The text follows the printed *bhāṣārtha*, including its parenthesized word glosses, alternative interpretations and abbreviated repetitions. Spacing, spelling and punctuation have been normalized. The Ved Portal transcription attributed to Trivedi was collated against the printed edition. [Trivedi scan](https://archive.org/details/AtharvaVedaBhashyamTrivediKshemakarandas) · [Ved Portal transcription](https://www.xn--j2b3a4c.com/atharvaveda/1/2/0/1)

**English.** William Dwight Whitney, *Atharva-Veda Saṃhitā*, edited by Charles Rockwell Lanman (1905), volume I, printed pp. 1–36 for Book I and pp. 37–83 for Book II. The field contains the numbered translation, including editorial brackets, expressions of uncertainty and shortened refrains. Paragraphs of critical notes are excluded. The English Wikisource transcription was collated against the scan. In 1.2.3 the print reads “(? ṛbhú)”. [Whitney–Lanman scan](https://archive.org/details/atharvavedasamhi01whituoft) · [Wikisource Book I](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_I)

Both historical translations are in the public domain. English Wikisource contributors are credited for their digital transcription under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The Sanskrit text is credited to Sanskrit Wikisource contributors and redistributed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). The [accented transcription, revision 339066](https://sa.wikisource.org/w/index.php?oldid=339066), supplies the text and hymn headings. The [Atharvaveda catalogue](https://sa.wikisource.org/w/index.php?oldid=323811) identifies the Shaunaka recension.

## Translation pages for kanda 1

Page numbers refer to the printed volumes. The English links open the transcription revision used for that sukta.

| Sukta | Mantras | Trivedi, printed pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/) | 4 | 1–6 | [1–2](https://en.wikisource.org/w/index.php?oldid=4606225) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/2/) | 4 | 6–11 | [3](https://en.wikisource.org/w/index.php?oldid=4563158) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/3/) | 9 | 12–18 | [4](https://en.wikisource.org/w/index.php?oldid=4563161) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/4/) | 4 | 19–22 | [5](https://en.wikisource.org/w/index.php?oldid=4563164) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/) | 4 | 23–26 | [5–6](https://en.wikisource.org/w/index.php?oldid=4563167) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/6/) | 4 | 27–30 | [6](https://en.wikisource.org/w/index.php?oldid=4563170) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/7/) | 7 | 31–37 | [7–8](https://en.wikisource.org/w/index.php?oldid=4563173) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/8/) | 4 | 38–42 | [8–9](https://en.wikisource.org/w/index.php?oldid=4563176) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/9/) | 4 | 43–47 | [9–10](https://en.wikisource.org/w/index.php?oldid=4563179) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/10/) | 4 | 48–51 | [10](https://en.wikisource.org/w/index.php?oldid=4610197) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/11/) | 6 | 53–59 | [11–12](https://en.wikisource.org/w/index.php?oldid=4563185) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/12/) | 4 | 61–66 | [13–14](https://en.wikisource.org/w/index.php?oldid=4563188) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/13/) | 4 | 67–71 | [14–15](https://en.wikisource.org/w/index.php?oldid=4563192) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/14/) | 4 | 72–76 | [15–16](https://en.wikisource.org/w/index.php?oldid=4563195) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/15/) | 4 | 77–80 | [16–17](https://en.wikisource.org/w/index.php?oldid=4563198) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/16/) | 4 | 81–85 | [17–18](https://en.wikisource.org/w/index.php?oldid=4610199) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/17/) | 4 | 86–89 | [18](https://en.wikisource.org/w/index.php?oldid=4610200) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/18/) | 4 | 90–94 | [19](https://en.wikisource.org/w/index.php?oldid=4563291) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/19/) | 4 | 95–99 | [20](https://en.wikisource.org/w/index.php?oldid=4563294) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/20/) | 4 | 100–103 | [21](https://en.wikisource.org/w/index.php?oldid=4563298) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/21/) | 4 | 104–108 | [22](https://en.wikisource.org/w/index.php?oldid=4563303) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/22/) | 4 | 109–112 | [23](https://en.wikisource.org/w/index.php?oldid=4563306) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/23/) | 4 | 114–117 | [24](https://en.wikisource.org/w/index.php?oldid=4563410) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/24/) | 4 | 119–122 | [24–25](https://en.wikisource.org/w/index.php?oldid=4563315) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/25/) | 4 | 124–127 | [25–26](https://en.wikisource.org/w/index.php?oldid=4563318) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/26/) | 4 | 128–131 | [26–27](https://en.wikisource.org/w/index.php?oldid=4563330) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/27/) | 4 | 131–135 | [27–28](https://en.wikisource.org/w/index.php?oldid=4563335) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/28/) | 4 | 136–139 | [28–29](https://en.wikisource.org/w/index.php?oldid=4563339) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/29/) | 6 | 140–145 | [29–30](https://en.wikisource.org/w/index.php?oldid=4563342) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/30/) | 4 | 146–151 | [30–31](https://en.wikisource.org/w/index.php?oldid=4563347) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/31/) | 4 | 153–157 | [31–32](https://en.wikisource.org/w/index.php?oldid=4563351) |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/32/) | 4 | 157–161 | [32–33](https://en.wikisource.org/w/index.php?oldid=4563358) |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/33/) | 4 | 162–166 | [33–34](https://en.wikisource.org/w/index.php?oldid=4563361) |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/34/) | 5 | 167–172 | [34–35](https://en.wikisource.org/w/index.php?oldid=4563366) |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/35/) | 4 | 173–177 | [35–36](https://en.wikisource.org/w/index.php?oldid=4563370) |

## Translation pages for kanda 2

The 36 suktas below contain 207 mantras. The Hindi page numbers refer to [Trivedi’s 1913 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%202.%20%20Trivedi%2C%20kshemkarandas.%201913.%20sanskrit.%20Veda.%20215%20pgs.%22.pdf#page=8). The [Ved Portal transcription](https://www.xn--j2b3a4c.com/atharvaveda/2/1/0/1) identifies Trivedi as the translator. The English links open the individual hymn revisions from [Whitney’s Book II](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_II). Page ranges identify the translated verses in the printed editions.

On printed p. 63 Whitney abbreviates 2.20–23, grouping verses 2–5 of each hymn. For these 20 English records, the API expands the repeated wording from the corresponding verse of 2.19 with the address printed for that hymn. In 2.23 the address is plural and the possessive becomes “yours”. Separately numbered abbreviations elsewhere follow the edition. In 2.3.6 the English parenthesis follows the scan. In 2.33.3 the Hindi ends at the close of the printed *bhāṣārtha*, before the commentary and grammatical notes.

| Sukta | Mantras | Trivedi, printed pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/1/) | 5 | 179–186 | [37–39](https://en.wikisource.org/w/index.php?oldid=4610202) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/2/) | 5 | 188–195 | [39–40](https://en.wikisource.org/w/index.php?oldid=4610203) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/3/) | 6 | 195–200 | [40–41](https://en.wikisource.org/w/index.php?oldid=4610206) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/4/) | 6 | 201–206 | [42–43](https://en.wikisource.org/w/index.php?oldid=4610207) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/5/) | 7 | 206–215 | [43–45](https://en.wikisource.org/w/index.php?oldid=4610208) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/6/) | 5 | 216–221 | [46–47](https://en.wikisource.org/w/index.php?oldid=4610209) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/7/) | 5 | 222–226 | [47–48](https://en.wikisource.org/w/index.php?oldid=4610210) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/8/) | 5 | 227–231 | [48–49](https://en.wikisource.org/w/index.php?oldid=4610211) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/9/) | 5 | 232–237 | [50](https://en.wikisource.org/w/index.php?oldid=4610212) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/10/) | 8 | 238–247 | [51–52](https://en.wikisource.org/w/index.php?oldid=4610213) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/11/) | 5 | 247–251 | [53](https://en.wikisource.org/w/index.php?oldid=4610214) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/12/) | 8 | 251–260 | [54–55](https://en.wikisource.org/w/index.php?oldid=4610215) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/13/) | 5 | 261–266 | [56–57](https://en.wikisource.org/w/index.php?oldid=4610216) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/14/) | 6 | 267–273 | [58–59](https://en.wikisource.org/w/index.php?oldid=4610217) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/15/) | 6 | 274–277 | [59–60](https://en.wikisource.org/w/index.php?oldid=4610218) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/16/) | 5 | 278–280 | [60](https://en.wikisource.org/w/index.php?oldid=4610219) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/17/) | 7 | 280–283 | [61](https://en.wikisource.org/w/index.php?oldid=4610220) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/18/) | 5 | 283–285 | [62](https://en.wikisource.org/w/index.php?oldid=4610221) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/19/) | 5 | 286–288 | [62–63](https://en.wikisource.org/w/index.php?oldid=4610222) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/20/) | 5 | 289–290 | [63](https://en.wikisource.org/w/index.php?oldid=4610224) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/21/) | 5 | 291–292 | [63](https://en.wikisource.org/w/index.php?oldid=4610225) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/22/) | 5 | 293–294 | [63](https://en.wikisource.org/w/index.php?oldid=4610226) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/23/) | 5 | 295–296 | [63](https://en.wikisource.org/w/index.php?oldid=4610227) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/24/) | 8 | 297–302 | [64](https://en.wikisource.org/w/index.php?oldid=4610228) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/25/) | 5 | 302–307 | [64–66](https://en.wikisource.org/w/index.php?oldid=4610229) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/26/) | 5 | 308–313 | [66](https://en.wikisource.org/w/index.php?oldid=4610230) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/27/) | 7 | 314–320 | [67–68](https://en.wikisource.org/w/index.php?oldid=4610231) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/28/) | 5 | 321–326 | [68–69](https://en.wikisource.org/w/index.php?oldid=4610232) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/29/) | 7 | 327–335 | [70–71](https://en.wikisource.org/w/index.php?oldid=4610233) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/30/) | 5 | 336–340 | [72–73](https://en.wikisource.org/w/index.php?oldid=4610234) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/31/) | 5 | 341–346 | [73–74](https://en.wikisource.org/w/index.php?oldid=4610235) |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/32/) | 6 | 347–351 | [74–75](https://en.wikisource.org/w/index.php?oldid=4610236) |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/33/) | 7 | 352–359 | [76–77](https://en.wikisource.org/w/index.php?oldid=4610237) |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/34/) | 5 | 360–365 | [77–78](https://en.wikisource.org/w/index.php?oldid=4610238) |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/35/) | 5 | 366–371 | [79–80](https://en.wikisource.org/w/index.php?oldid=4610239) |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/36/) | 8 | 372–381 | [81–83](https://en.wikisource.org/w/index.php?oldid=4610240) |

## Numbering

The URL ends in the mantra’s one-based reading position within its sukta. The JSON field `number` holds that position and `printed_number` holds the terminal number in the transcription. For example, the [second consecutive reading labelled 22 in 20.96](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/23/) has `number: 23` and `printed_number: 22`.

A `null` printed number marks an unnumbered stanza. This applies to 6.56.1, 15.16.2 and the 313 stanzas of kanda 11. The kanda 11 stanza counts also follow the [separately numbered chapter, revision 125018](https://sa.wikisource.org/w/index.php?oldid=125018). Some kanda 11 headings include an alternate sukta number, recorded in `alternate_sukta`. Kanda 15 subdivisions appear in `source_section` when the source gives a colon-separated heading.

The import removes ancillary numbering and typesetting labels and moves terminal numbers into metadata. It retains the source wording, accents, punctuation before the number and line breaks within each mantra.

## Reproduce the data

Run `python3 scripts/import_atharvaveda.py` with Python 3.9 or later and an internet connection. The importer checks the pinned source revision and its SHA-256 digest. It writes one JSON file per kanda in [editions/shaunaka/kandas](editions/shaunaka/kandas). The website reads these files during its Pages build.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../atharvaveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
