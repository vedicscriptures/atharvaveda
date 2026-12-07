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

Every numbered mantra in this collection has an `iast` transliteration of its accented Sanskrit. All 5,933 mantras across the 20 kandas have `translations.hi` and `translations.en`. The tables below identify the editions and the passages translated by the project.

**Hindi.** Kshemkarandas Trivedi, *Atharvaveda Bhashyam*, kanda 1 (1912), printed pp. 1–177, kanda 2 (1913), printed pp. 179–381, and the scans of kandas 3–20 linked below. The sixth kanda is available in a separate [scan of the 1916 volume](https://archive.org/details/in.ernet.dli.2015.345680). The text follows the printed *bhāṣārtha*, including its parenthesized word glosses, alternative interpretations and abbreviated repetitions. Spacing, spelling and punctuation have been normalized. The Ved Portal transcription attributed to Trivedi was collated against the printed edition. [Trivedi scan](https://archive.org/details/AtharvaVedaBhashyamTrivediKshemakarandas) · [Ved Portal transcription](https://www.xn--j2b3a4c.com/atharvaveda/1/2/0/1)

**English.** William Dwight Whitney, *Atharva-Veda Saṃhitā*, edited by Charles Rockwell Lanman (1905), volumes I–II, printed pp. 1–1009 for Books I–XIX. The field contains the numbered translation, including editorial brackets, expressions of uncertainty and shortened refrains. Paragraphs of critical notes are excluded. The English Wikisource transcription was collated against the scan. In 1.2.3 the print reads “(? ṛbhú)”. [Volume I](https://archive.org/details/atharvavedasamhi01whituoft) · [Volume II](https://archive.org/details/atharvavedasamhi02whituoft) · [Wikisource Book I](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_I)

For Book XX the English is based on Ralph T. H. Griffith, *The Hymns of the Atharva-Veda*, volume II, pp. 321–451 and 455–457 in the 1917 edition. Griffith’s abbreviated repetitions, Latin passages and differences in verse division are documented in the [kanda 20 table](#translation-pages-for-kanda-20). [Printed edition](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf) · [Griffith transcription](https://sacred-texts.com/hin/av/avbook20.htm)

The historical translations by Trivedi, Whitney and Griffith are in the public domain. The project translations identified below are released under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). English Wikisource contributors are credited for their digital transcription under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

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

## Translation pages for kanda 3

These 31 suktas contain 230 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1914 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%203.%20%20Trivedi%2C%20kshemakaran%20das.%201914.%20sanskrit.%20Veda%20atharvaved.%20253%20pgs.%22.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/3/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to the revision of each hymn in [Whitney–Lanman, Book III](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_III).

Trivedi translates 3.24.3–4 as a single sentence. Both Hindi records carry the joint gloss with its original double reference. The English records follow Whitney’s separate verses.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/1/) | 6 | 6–12 | [84–85](https://en.wikisource.org/w/index.php?oldid=4606223) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/2/) | 6 | 13–18 | [86–87](https://en.wikisource.org/w/index.php?oldid=4605477) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/3/) | 6 | 19–26 | [87–89](https://en.wikisource.org/w/index.php?oldid=4605478) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/4/) | 7 | 27–35 | [89–91](https://en.wikisource.org/w/index.php?oldid=4605479) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/5/) | 8 | 35–43 | [91–92](https://en.wikisource.org/w/index.php?oldid=4605480) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/6/) | 8 | 44–51 | [92–94](https://en.wikisource.org/w/index.php?oldid=4605483) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/7/) | 7 | 51–58 | [94–95](https://en.wikisource.org/w/index.php?oldid=4605484) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/8/) | 6 | 59–65 | [96–98](https://en.wikisource.org/w/index.php?oldid=4605485) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/9/) | 6 | 66–71 | [98–99](https://en.wikisource.org/w/index.php?oldid=4605486) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/10/) | 13 | 72–86 | [99–103](https://en.wikisource.org/w/index.php?oldid=4605487) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/11/) | 8 | 87–95 | [103–104](https://en.wikisource.org/w/index.php?oldid=4605488) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/12/) | 9 | 96–105 | [104–107](https://en.wikisource.org/w/index.php?oldid=4605489) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/13/) | 7 | 106–112 | [107–109](https://en.wikisource.org/w/index.php?oldid=4605490) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/14/) | 6 | 113–118 | [109–111](https://en.wikisource.org/w/index.php?oldid=4605493) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/15/) | 8 | 119–127 | [111–113](https://en.wikisource.org/w/index.php?oldid=4605494) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/16/) | 7 | 128–135 | [113–114](https://en.wikisource.org/w/index.php?oldid=4605496) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/17/) | 9 | 136–144 | [114–117](https://en.wikisource.org/w/index.php?oldid=4605497) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/18/) | 6 | 145–150 | [117–119](https://en.wikisource.org/w/index.php?oldid=4605498) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/19/) | 8 | 151–158 | [119–121](https://en.wikisource.org/w/index.php?oldid=4605499) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/20/) | 10 | 159–167 | [121–123](https://en.wikisource.org/w/index.php?oldid=4605500) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/21/) | 10 | 168–177 | [123–126](https://en.wikisource.org/w/index.php?oldid=4605501) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/22/) | 6 | 177–182 | [126–127](https://en.wikisource.org/w/index.php?oldid=4605502) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/23/) | 6 | 183–188 | [127–128](https://en.wikisource.org/w/index.php?oldid=4605503) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/24/) | 7 | 189–195 | [129–130](https://en.wikisource.org/w/index.php?oldid=4605578) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/25/) | 6 | 196–201 | [130–131](https://en.wikisource.org/w/index.php?oldid=4605579) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/26/) | 6 | 202–207 | [131–132](https://en.wikisource.org/w/index.php?oldid=4605580) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/27/) | 6 | 208–214 | [133–134](https://en.wikisource.org/w/index.php?oldid=4605581) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/28/) | 6 | 215–221 | [134–135](https://en.wikisource.org/w/index.php?oldid=4605582) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/29/) | 8 | 222–230 | [135–137](https://en.wikisource.org/w/index.php?oldid=4605512) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/30/) | 7 | 230–237 | [137–139](https://en.wikisource.org/w/index.php?oldid=4605513) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/31/) | 11 | 237–245 | [139–141](https://en.wikisource.org/w/index.php?oldid=4605514) |

## Translation pages for kanda 4

These 40 suktas contain 324 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1925 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%204.%20%20Trivedi%2C%20kshemkaran%20das.%201925.%20sanskrit.%20Vaidik%20granth.%20304%20pgs.%22.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/4/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to the revision of each hymn in [Whitney–Lanman, Book IV](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_IV).

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/1/) | 7 | 6–15 | [142–145](https://en.wikisource.org/w/index.php?oldid=4606325) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/2/) | 8 | 16–25 | [145–148](https://en.wikisource.org/w/index.php?oldid=4606327) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/3/) | 7 | 26–31 | [148–149](https://en.wikisource.org/w/index.php?oldid=4606328) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/4/) | 8 | 32–38 | [149–151](https://en.wikisource.org/w/index.php?oldid=4606329) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/5/) | 7 | 39–45 | [151–152](https://en.wikisource.org/w/index.php?oldid=4606330) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/6/) | 8 | 46–53 | [152–154](https://en.wikisource.org/w/index.php?oldid=4606331) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/7/) | 7 | 53–59 | [154–156](https://en.wikisource.org/w/index.php?oldid=4606332) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/8/) | 7 | 60–65 | [156–158](https://en.wikisource.org/w/index.php?oldid=4606333) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/9/) | 10 | 66–75 | [158–161](https://en.wikisource.org/w/index.php?oldid=4606334) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/10/) | 7 | 75–81 | [161–163](https://en.wikisource.org/w/index.php?oldid=4606335) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/11/) | 12 | 82–94 | [163–166](https://en.wikisource.org/w/index.php?oldid=4606336) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/12/) | 7 | 94–99 | [166–168](https://en.wikisource.org/w/index.php?oldid=4606337) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/) | 7 | 99–104 | [168–169](https://en.wikisource.org/w/index.php?oldid=4606339) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/14/) | 9 | 105–113 | [169–172](https://en.wikisource.org/w/index.php?oldid=4606340) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/15/) | 16 | 114–127 | [172–176](https://en.wikisource.org/w/index.php?oldid=4606341) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/16/) | 9 | 128–135 | [176–178](https://en.wikisource.org/w/index.php?oldid=4606342) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/17/) | 8 | 136–141 | [179–180](https://en.wikisource.org/w/index.php?oldid=4606343) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/18/) | 8 | 142–147 | [181–182](https://en.wikisource.org/w/index.php?oldid=4606344) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/19/) | 8 | 148–153 | [182–184](https://en.wikisource.org/w/index.php?oldid=4606345) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/20/) | 9 | 154–160 | [184–186](https://en.wikisource.org/w/index.php?oldid=4606346) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/21/) | 7 | 161–168 | [186–188](https://en.wikisource.org/w/index.php?oldid=4606347) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/22/) | 7 | 169–174 | [188–189](https://en.wikisource.org/w/index.php?oldid=4606348) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/23/) | 7 | 175–181 | [190–191](https://en.wikisource.org/w/index.php?oldid=4606349) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/24/) | 7 | 181–188 | [191–193](https://en.wikisource.org/w/index.php?oldid=4606350) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/25/) | 7 | 188–194 | [193–194](https://en.wikisource.org/w/index.php?oldid=4606351) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/26/) | 7 | 195–200 | [194–195](https://en.wikisource.org/w/index.php?oldid=4606352) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/27/) | 7 | 201–206 | [196–197](https://en.wikisource.org/w/index.php?oldid=4606353) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/28/) | 7 | 207–212 | [197–198](https://en.wikisource.org/w/index.php?oldid=4606355) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/29/) | 7 | 213–219 | [198–199](https://en.wikisource.org/w/index.php?oldid=4606356) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/30/) | 8 | 220–227 | [200–201](https://en.wikisource.org/w/index.php?oldid=4606357) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/) | 7 | 228–233 | [201–203](https://en.wikisource.org/w/index.php?oldid=4606358) |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/32/) | 7 | 234–240 | [203–204](https://en.wikisource.org/w/index.php?oldid=4606359) |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/33/) | 8 | 241–245 | [205](https://en.wikisource.org/w/index.php?oldid=4606360) |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/34/) | 8 | 246–254 | [206–208](https://en.wikisource.org/w/index.php?oldid=4606361) |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/35/) | 7 | 255–261 | [208–209](https://en.wikisource.org/w/index.php?oldid=4606362) |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/36/) | 10 | 261–268 | [209–211](https://en.wikisource.org/w/index.php?oldid=4606363) |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/37/) | 12 | 268–277 | [211–213](https://en.wikisource.org/w/index.php?oldid=4606364) |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/38/) | 7 | 278–284 | [214–216](https://en.wikisource.org/w/index.php?oldid=4606365) |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/39/) | 10 | 285–291 | [216–217](https://en.wikisource.org/w/index.php?oldid=4606366) |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/40/) | 8 | 292–296 | [218–219](https://en.wikisource.org/w/index.php?oldid=4606367) |

## Translation pages for kanda 5

These 31 suktas contain 376 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1925 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%205.%20%20Trivedi%2C%20kshemkaran%20das.%201925.%20sanskrit.%20Vaidik%20granth.%20272%20pgs.%22.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/5/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to the revision of each hymn in [Whitney–Lanman, Book V](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_V).

For 5.27 the API follows the twelve main verse numbers. Whitney also prints an alternate division in brackets.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/1/) | 9 | 6–16 | [220–222](https://en.wikisource.org/w/index.php?oldid=4606820) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/2/) | 9 | 17–25 | [223–224](https://en.wikisource.org/w/index.php?oldid=4606821) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/3/) | 11 | 26–35 | [224–227](https://en.wikisource.org/w/index.php?oldid=4606822) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/4/) | 10 | 35–41 | [227–228](https://en.wikisource.org/w/index.php?oldid=4606823) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/5/) | 9 | 42–49 | [228–230](https://en.wikisource.org/w/index.php?oldid=4606824) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/6/) | 14 | 49–59 | [230–232](https://en.wikisource.org/w/index.php?oldid=4606825) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/7/) | 10 | 60–66 | [232–233](https://en.wikisource.org/w/index.php?oldid=4606826) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/8/) | 9 | 66–73 | [233–235](https://en.wikisource.org/w/index.php?oldid=4606827) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/9/) | 8 | 73–76 | [235](https://en.wikisource.org/w/index.php?oldid=4606828) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/10/) | 8 | 77–79 | [236](https://en.wikisource.org/w/index.php?oldid=4606829) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/11/) | 11 | 80–89 | [236–239](https://en.wikisource.org/w/index.php?oldid=4606830) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/) | 11 | 90–100 | [239–241](https://en.wikisource.org/w/index.php?oldid=4606831) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/13/) | 11 | 101–109 | [242–244](https://en.wikisource.org/w/index.php?oldid=4606832) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/14/) | 13 | 109–117 | [244–246](https://en.wikisource.org/w/index.php?oldid=4606833) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/15/) | 11 | 118–120 | [246–247](https://en.wikisource.org/w/index.php?oldid=4606834) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/16/) | 11 | 121–123 | [247](https://en.wikisource.org/w/index.php?oldid=4606835) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/17/) | 18 | 124–137 | [247–250](https://en.wikisource.org/w/index.php?oldid=4606836) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/18/) | 15 | 137–147 | [250–252](https://en.wikisource.org/w/index.php?oldid=4606837) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/19/) | 15 | 148–158 | [252–254](https://en.wikisource.org/w/index.php?oldid=4606838) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/20/) | 12 | 159–168 | [254–257](https://en.wikisource.org/w/index.php?oldid=4606839) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/21/) | 12 | 169–176 | [257–258](https://en.wikisource.org/w/index.php?oldid=4606840) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/22/) | 14 | 177–186 | [259–261](https://en.wikisource.org/w/index.php?oldid=4606841) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/23/) | 13 | 187–195 | [261–263](https://en.wikisource.org/w/index.php?oldid=4606842) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/24/) | 17 | 196–202 | [263–265](https://en.wikisource.org/w/index.php?oldid=4606844) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/25/) | 13 | 203–210 | [265–267](https://en.wikisource.org/w/index.php?oldid=4606845) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/26/) | 12 | 210–216 | [267–269](https://en.wikisource.org/w/index.php?oldid=4606846) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/27/) | 12 | 217–224 | [269–271](https://en.wikisource.org/w/index.php?oldid=4606847) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/28/) | 14 | 224–236 | [272–274](https://en.wikisource.org/w/index.php?oldid=4606848) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/29/) | 15 | 236–246 | [274–276](https://en.wikisource.org/w/index.php?oldid=4606849) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/30/) | 17 | 246–257 | [276–278](https://en.wikisource.org/w/index.php?oldid=4606851) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/31/) | 12 | 258–264 | [278–280](https://en.wikisource.org/w/index.php?oldid=4606852) |

## Translation pages for kanda 6

These 142 suktas contain 454 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1916 scan](https://archive.org/download/in.ernet.dli.2015.345680/2015.345680.Atharvedabhashyam-vol.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/6/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to the revision of each hymn in [Whitney–Lanman, Book VI](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_VI).

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/1/) | 3 | 8–10 | [281–282](https://en.wikisource.org/w/index.php?oldid=4808513) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/2/) | 3 | 10–12 | [283](https://en.wikisource.org/w/index.php?oldid=4609976) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/3/) | 3 | 12–15 | [283–284](https://en.wikisource.org/w/index.php?oldid=4609977) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/4/) | 3 | 16–17 | [284–285](https://en.wikisource.org/w/index.php?oldid=4609978) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/5/) | 3 | 18–19 | [285](https://en.wikisource.org/w/index.php?oldid=4609979) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/6/) | 3 | 20–22 | [286](https://en.wikisource.org/w/index.php?oldid=4609981) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/7/) | 3 | 22–23 | [286–287](https://en.wikisource.org/w/index.php?oldid=4609982) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/8/) | 3 | 24–26 | [287](https://en.wikisource.org/w/index.php?oldid=4609983) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/9/) | 3 | 26–28 | [287–288](https://en.wikisource.org/w/index.php?oldid=4609984) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/10/) | 3 | 28–29 | [288](https://en.wikisource.org/w/index.php?oldid=4609985) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/11/) | 3 | 30–32 | [288–289](https://en.wikisource.org/w/index.php?oldid=4609986) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/12/) | 3 | 32–34 | [289–290](https://en.wikisource.org/w/index.php?oldid=4609987) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/13/) | 3 | 34–36 | [290](https://en.wikisource.org/w/index.php?oldid=4609988) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/14/) | 3 | 36–38 | [290–291](https://en.wikisource.org/w/index.php?oldid=4609989) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/15/) | 3 | 38–40 | [291](https://en.wikisource.org/w/index.php?oldid=4609990) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/16/) | 4 | 40–43 | [292–293](https://en.wikisource.org/w/index.php?oldid=4609991) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/17/) | 4 | 43–45 | [293](https://en.wikisource.org/w/index.php?oldid=4609992) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/18/) | 3 | 45–47 | [293–294](https://en.wikisource.org/w/index.php?oldid=4609993) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/19/) | 3 | 47–48 | [294](https://en.wikisource.org/w/index.php?oldid=4609994) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/20/) | 3 | 49–51 | [295](https://en.wikisource.org/w/index.php?oldid=4609995) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/21/) | 3 | 51–53 | [295–296](https://en.wikisource.org/w/index.php?oldid=4609996) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/22/) | 3 | 54–56 | [296–297](https://en.wikisource.org/w/index.php?oldid=4609997) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/23/) | 3 | 57–58 | [297–298](https://en.wikisource.org/w/index.php?oldid=4609998) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/24/) | 3 | 59–61 | [298](https://en.wikisource.org/w/index.php?oldid=4609999) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/25/) | 3 | 61–62 | [298–299](https://en.wikisource.org/w/index.php?oldid=4610000) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/26/) | 3 | 63–64 | [299](https://en.wikisource.org/w/index.php?oldid=4610001) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/27/) | 3 | 65–68 | [299–300](https://en.wikisource.org/w/index.php?oldid=4610002) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/28/) | 3 | 68–70 | [300–301](https://en.wikisource.org/w/index.php?oldid=4610003) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/29/) | 3 | 71–73 | [301](https://en.wikisource.org/w/index.php?oldid=4610004) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/30/) | 3 | 74–76 | [302](https://en.wikisource.org/w/index.php?oldid=4610005) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/31/) | 3 | 76–79 | [303–304](https://en.wikisource.org/w/index.php?oldid=4610006) |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/32/) | 3 | 81–83 | [304](https://en.wikisource.org/w/index.php?oldid=4610007) |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/33/) | 3 | 83–85 | [305](https://en.wikisource.org/w/index.php?oldid=4610008) |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/) | 5 | 85–87 | [306](https://en.wikisource.org/w/index.php?oldid=4610010) |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/35/) | 3 | 88–90 | [306–307](https://en.wikisource.org/w/index.php?oldid=4610011) |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/36/) | 3 | 90–91 | [307–308](https://en.wikisource.org/w/index.php?oldid=4610013) |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/37/) | 3 | 92–93 | [308](https://en.wikisource.org/w/index.php?oldid=4610014) |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/38/) | 4 | 94–96 | [309](https://en.wikisource.org/w/index.php?oldid=4610016) |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/39/) | 3 | 97–98 | [309–310](https://en.wikisource.org/w/index.php?oldid=4610017) |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/40/) | 3 | 99–101 | [310](https://en.wikisource.org/w/index.php?oldid=4610018) |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/41/) | 3 | 101–103 | [311](https://en.wikisource.org/w/index.php?oldid=4610019) |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/42/) | 3 | 104–105 | [311–312](https://en.wikisource.org/w/index.php?oldid=4610020) |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/43/) | 3 | 105–107 | [312](https://en.wikisource.org/w/index.php?oldid=4610021) |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/44/) | 3 | 107–109 | [312–313](https://en.wikisource.org/w/index.php?oldid=4610022) |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/45/) | 3 | 110–112 | [313–314](https://en.wikisource.org/w/index.php?oldid=4610023) |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/46/) | 3 | 112–114 | [314–315](https://en.wikisource.org/w/index.php?oldid=4610024) |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/47/) | 3 | 115–117 | [315](https://en.wikisource.org/w/index.php?oldid=4610025) |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/48/) | 3 | 118–119 | [316](https://en.wikisource.org/w/index.php?oldid=4610027) |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/49/) | 3 | 119–122 | [316–317](https://en.wikisource.org/w/index.php?oldid=4610028) |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/50/) | 3 | 123–125 | [317–318](https://en.wikisource.org/w/index.php?oldid=4610029) |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/51/) | 3 | 125–127 | [318–319](https://en.wikisource.org/w/index.php?oldid=4610031) |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/52/) | 3 | 128–130 | [319–320](https://en.wikisource.org/w/index.php?oldid=4610032) |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/53/) | 3 | 130–132 | [320–321](https://en.wikisource.org/w/index.php?oldid=4610033) |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/54/) | 3 | 133–134 | [321–322](https://en.wikisource.org/w/index.php?oldid=4610034) |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/55/) | 3 | 135–137 | [322](https://en.wikisource.org/w/index.php?oldid=4610035) |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/56/) | 3 | 138–140 | [323](https://en.wikisource.org/w/index.php?oldid=4610036) |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/57/) | 3 | 140–142 | [323–324](https://en.wikisource.org/w/index.php?oldid=4610037) |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/58/) | 3 | 143–144 | [324](https://en.wikisource.org/w/index.php?oldid=4610038) |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/59/) | 3 | 145–146 | [325](https://en.wikisource.org/w/index.php?oldid=4610039) |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/60/) | 3 | 147–149 | [325–326](https://en.wikisource.org/w/index.php?oldid=4610041) |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/61/) | 3 | 149–151 | [326–327](https://en.wikisource.org/w/index.php?oldid=4610042) |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/62/) | 3 | 152–154 | [327–328](https://en.wikisource.org/w/index.php?oldid=4610043) |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/63/) | 4 | 155–158 | [328–329](https://en.wikisource.org/w/index.php?oldid=4610044) |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/64/) | 3 | 158–160 | [329–330](https://en.wikisource.org/w/index.php?oldid=4610046) |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/65/) | 3 | 161–162 | [330](https://en.wikisource.org/w/index.php?oldid=4610047) |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/66/) | 3 | 163–165 | [330–331](https://en.wikisource.org/w/index.php?oldid=4610048) |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/67/) | 3 | 165–167 | [331](https://en.wikisource.org/w/index.php?oldid=4610051) |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/68/) | 3 | 167–169 | [332](https://en.wikisource.org/w/index.php?oldid=4610052) |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/69/) | 3 | 170–172 | [332–333](https://en.wikisource.org/w/index.php?oldid=4610053) |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/70/) | 3 | 172–174 | [333–334](https://en.wikisource.org/w/index.php?oldid=4610054) |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/71/) | 3 | 175–176 | [334–335](https://en.wikisource.org/w/index.php?oldid=4610056) |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/72/) | 3 | 177–179 | [335](https://en.wikisource.org/w/index.php?oldid=4610057) |
| [73](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/73/) | 3 | 180–182 | [335–336](https://en.wikisource.org/w/index.php?oldid=4610058) |
| [74](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/74/) | 3 | 183–185 | [336–337](https://en.wikisource.org/w/index.php?oldid=4610059) |
| [75](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/75/) | 3 | 185–188 | [337–338](https://en.wikisource.org/w/index.php?oldid=4610060) |
| [76](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/76/) | 4 | 188–191 | [338](https://en.wikisource.org/w/index.php?oldid=4610061) |
| [77](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/77/) | 3 | 191–193 | [338–339](https://en.wikisource.org/w/index.php?oldid=4610062) |
| [78](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/78/) | 3 | 193–195 | [339–340](https://en.wikisource.org/w/index.php?oldid=4610063) |
| [79](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/79/) | 3 | 195–197 | [340](https://en.wikisource.org/w/index.php?oldid=4610064) |
| [80](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/80/) | 3 | 197–199 | [340–341](https://en.wikisource.org/w/index.php?oldid=4610065) |
| [81](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/81/) | 3 | 200–201 | [341–342](https://en.wikisource.org/w/index.php?oldid=4610066) |
| [82](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/82/) | 3 | 202–204 | [342](https://en.wikisource.org/w/index.php?oldid=4610067) |
| [83](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/83/) | 4 | 204–207 | [342–343](https://en.wikisource.org/w/index.php?oldid=4610068) |
| [84](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/84/) | 4 | 208–211 | [343–344](https://en.wikisource.org/w/index.php?oldid=4610069) |
| [85](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/85/) | 3 | 211–213 | [344](https://en.wikisource.org/w/index.php?oldid=4610070) |
| [86](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/86/) | 3 | 213–215 | [345](https://en.wikisource.org/w/index.php?oldid=4610071) |
| [87](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/87/) | 3 | 215–217 | [345–346](https://en.wikisource.org/w/index.php?oldid=4610072) |
| [88](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/88/) | 3 | 218–220 | [346](https://en.wikisource.org/w/index.php?oldid=4610073) |
| [89](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/89/) | 3 | 220–222 | [347](https://en.wikisource.org/w/index.php?oldid=4610074) |
| [90](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/90/) | 3 | 222–224 | [347](https://en.wikisource.org/w/index.php?oldid=4610075) |
| [91](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/91/) | 3 | 225–227 | [348](https://en.wikisource.org/w/index.php?oldid=4610076) |
| [92](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/92/) | 3 | 227–230 | [348–349](https://en.wikisource.org/w/index.php?oldid=4610077) |
| [93](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/93/) | 3 | 230–233 | [349](https://en.wikisource.org/w/index.php?oldid=4610078) |
| [94](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/94/) | 3 | 233–235 | [350](https://en.wikisource.org/w/index.php?oldid=4610080) |
| [95](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/95/) | 3 | 235–237 | [350–351](https://en.wikisource.org/w/index.php?oldid=4610081) |
| [96](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/96/) | 3 | 237–239 | [351](https://en.wikisource.org/w/index.php?oldid=4610084) |
| [97](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/97/) | 3 | 240–242 | [351–352](https://en.wikisource.org/w/index.php?oldid=4610085) |
| [98](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/98/) | 3 | 243–245 | [352–353](https://en.wikisource.org/w/index.php?oldid=4610086) |
| [99](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/99/) | 3 | 246–247 | [353](https://en.wikisource.org/w/index.php?oldid=4610087) |
| [100](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/100/) | 3 | 248–249 | [354](https://en.wikisource.org/w/index.php?oldid=4610088) |
| [101](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/101/) | 3 | 250–251 | [354–355](https://en.wikisource.org/w/index.php?oldid=4610089) |
| [102](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/102/) | 3 | 252–254 | [355](https://en.wikisource.org/w/index.php?oldid=4610090) |
| [103](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/103/) | 3 | 254–256 | [356](https://en.wikisource.org/w/index.php?oldid=4610091) |
| [104](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/104/) | 3 | 256–258 | [356](https://en.wikisource.org/w/index.php?oldid=4610092) |
| [105](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/105/) | 3 | 259–260 | [357](https://en.wikisource.org/w/index.php?oldid=4610093) |
| [106](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/106/) | 3 | 260–262 | [357–358](https://en.wikisource.org/w/index.php?oldid=4610094) |
| [107](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/107/) | 4 | 263–264 | [358](https://en.wikisource.org/w/index.php?oldid=4610095) |
| [108](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/108/) | 5 | 265–268 | [358–359](https://en.wikisource.org/w/index.php?oldid=4610096) |
| [109](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/109/) | 3 | 269–270 | [359–360](https://en.wikisource.org/w/index.php?oldid=4610097) |
| [110](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/110/) | 3 | 271–273 | [360–361](https://en.wikisource.org/w/index.php?oldid=4610098) |
| [111](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/111/) | 4 | 273–275 | [361](https://en.wikisource.org/w/index.php?oldid=4610099) |
| [112](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/112/) | 3 | 276–278 | [362](https://en.wikisource.org/w/index.php?oldid=4610100) |
| [113](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/113/) | 3 | 279–281 | [362–363](https://en.wikisource.org/w/index.php?oldid=4610101) |
| [114](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/114/) | 3 | 281–283 | [363–364](https://en.wikisource.org/w/index.php?oldid=4610103) |
| [115](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/115/) | 3 | 284–285 | [364–365](https://en.wikisource.org/w/index.php?oldid=4610105) |
| [116](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/116/) | 3 | 286–288 | [365–366](https://en.wikisource.org/w/index.php?oldid=4610106) |
| [117](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/117/) | 3 | 288–291 | [366–367](https://en.wikisource.org/w/index.php?oldid=4610107) |
| [118](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/118/) | 3 | 291–293 | [367–368](https://en.wikisource.org/w/index.php?oldid=4610108) |
| [119](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/119/) | 3 | 294–296 | [368–369](https://en.wikisource.org/w/index.php?oldid=4610109) |
| [120](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/120/) | 3 | 296–299 | [369–370](https://en.wikisource.org/w/index.php?oldid=4610110) |
| [121](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/121/) | 4 | 299–302 | [370–371](https://en.wikisource.org/w/index.php?oldid=4610112) |
| [122](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/122/) | 5 | 302–307 | [371–372](https://en.wikisource.org/w/index.php?oldid=4610113) |
| [123](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/123/) | 5 | 307–310 | [372–373](https://en.wikisource.org/w/index.php?oldid=4610114) |
| [124](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/124/) | 3 | 311–313 | [373–374](https://en.wikisource.org/w/index.php?oldid=4610115) |
| [125](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/125/) | 3 | 314–316 | [374–375](https://en.wikisource.org/w/index.php?oldid=4610116) |
| [126](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/126/) | 3 | 317–319 | [375–376](https://en.wikisource.org/w/index.php?oldid=4610117) |
| [127](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/127/) | 3 | 319–321 | [376](https://en.wikisource.org/w/index.php?oldid=4610118) |
| [128](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/128/) | 4 | 321–323 | [377–378](https://en.wikisource.org/w/index.php?oldid=4610119) |
| [129](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/129/) | 3 | 324–325 | [378](https://en.wikisource.org/w/index.php?oldid=4610120) |
| [130](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/130/) | 4 | 326–328 | [379](https://en.wikisource.org/w/index.php?oldid=4610121) |
| [131](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/131/) | 3 | 329–330 | [379–380](https://en.wikisource.org/w/index.php?oldid=4610122) |
| [132](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/132/) | 5 | 331–333 | [380](https://en.wikisource.org/w/index.php?oldid=4610123) |
| [133](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/133/) | 5 | 333–337 | [380–381](https://en.wikisource.org/w/index.php?oldid=4610124) |
| [134](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/134/) | 3 | 337–339 | [381–382](https://en.wikisource.org/w/index.php?oldid=4610125) |
| [135](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/135/) | 3 | 339–341 | [382](https://en.wikisource.org/w/index.php?oldid=4610126) |
| [136](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/136/) | 3 | 341–342 | [383](https://en.wikisource.org/w/index.php?oldid=4610127) |
| [137](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/137/) | 3 | 343–344 | [383](https://en.wikisource.org/w/index.php?oldid=4610129) |
| [138](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/138/) | 5 | 345–348 | [384](https://en.wikisource.org/w/index.php?oldid=4610131) |
| [139](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/139/) | 5 | 349–352 | [384–385](https://en.wikisource.org/w/index.php?oldid=4610132) |
| [140](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/140/) | 3 | 352–354 | [385–386](https://en.wikisource.org/w/index.php?oldid=4610133) |
| [141](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/141/) | 3 | 355–356 | [386–387](https://en.wikisource.org/w/index.php?oldid=4610134) |
| [142](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/142/) | 3 | 357–358 | [387](https://en.wikisource.org/w/index.php?oldid=4610135) |

## Translation pages for kanda 7

These 118 suktas contain 286 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1916 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%207.%20%20Trivedi%2C%20kshemakaran%20das.%201916.%20sanskrit.%20Vaidik%20sahitya.%20262%20pgs.%22.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/7/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to each hymn revision in [Whitney–Lanman, Book VII](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_VII).

For 7.109 the English text follows the [2013 Wikisource revision](https://en.wikisource.org/w/index.php?oldid=4544194), checked against printed pp. 464–465. At 7.80.1 both translators include the opening words about the full moon that are absent from the dataset’s Sanskrit transcription. English verse references in parentheses use the alternative numbering printed with the hymns.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/1/) | 2 | 10–12 | [389–390](https://en.wikisource.org/w/index.php?oldid=4412593) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/2/) | 1 | 13 | [390](https://en.wikisource.org/w/index.php?oldid=4412594) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/3/) | 1 | 14 | [390](https://en.wikisource.org/w/index.php?oldid=4412595) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/4/) | 1 | 15 | [391](https://en.wikisource.org/w/index.php?oldid=4412596) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/5/) | 5 | 16–20 | [391–392](https://en.wikisource.org/w/index.php?oldid=4412598) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/6/) | 4 | 21–24 | [392–394](https://en.wikisource.org/w/index.php?oldid=4412601) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/7/) | 1 | 25–26 | [394](https://en.wikisource.org/w/index.php?oldid=4412602) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/8/) | 1 | 26–27 | [394](https://en.wikisource.org/w/index.php?oldid=4412603) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/9/) | 4 | 27–30 | [395](https://en.wikisource.org/w/index.php?oldid=4414868) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/10/) | 1 | 30–31 | [395–396](https://en.wikisource.org/w/index.php?oldid=4416017) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/11/) | 1 | 32 | [396](https://en.wikisource.org/w/index.php?oldid=4417404) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/12/) | 4 | 33–35 | [396–397](https://en.wikisource.org/w/index.php?oldid=4417403) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/13/) | 2 | 35–36 | [397](https://en.wikisource.org/w/index.php?oldid=4417405) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/14/) | 4 | 37–40 | [397–399](https://en.wikisource.org/w/index.php?oldid=4420997) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/15/) | 1 | 41 | [399](https://en.wikisource.org/w/index.php?oldid=4420999) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/16/) | 1 | 42 | [399](https://en.wikisource.org/w/index.php?oldid=4421001) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/17/) | 4 | 43–45 | [399–400](https://en.wikisource.org/w/index.php?oldid=4425785) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/18/) | 2 | 46–47 | [400–401](https://en.wikisource.org/w/index.php?oldid=4425786) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/19/) | 1 | 48 | [401](https://en.wikisource.org/w/index.php?oldid=4425787) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/20/) | 6 | 49–53 | [402–403](https://en.wikisource.org/w/index.php?oldid=4434109) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/21/) | 1 | 54 | [403](https://en.wikisource.org/w/index.php?oldid=4434111) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/22/) | 2 | 55–56 | [403–404](https://en.wikisource.org/w/index.php?oldid=4434113) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/23/) | 1 | 57 | [404](https://en.wikisource.org/w/index.php?oldid=4434115) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/24/) | 1 | 57–58 | [404](https://en.wikisource.org/w/index.php?oldid=4434118) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/25/) | 2 | 58–60 | [404–405](https://en.wikisource.org/w/index.php?oldid=4438419) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/26/) | 8 | 60–66 | [405–407](https://en.wikisource.org/w/index.php?oldid=4438421) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/27/) | 1 | 67–68 | [407](https://en.wikisource.org/w/index.php?oldid=4438424) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/28/) | 1 | 68–69 | [407–408](https://en.wikisource.org/w/index.php?oldid=4439292) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/29/) | 2 | 69–71 | [408–409](https://en.wikisource.org/w/index.php?oldid=4441046) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/30/) | 1 | 71–72 | [409](https://en.wikisource.org/w/index.php?oldid=4441047) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/31/) | 1 | 72–73 | [409](https://en.wikisource.org/w/index.php?oldid=4441048) |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/32/) | 1 | 73–74 | [409–410](https://en.wikisource.org/w/index.php?oldid=4443132) |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/33/) | 1 | 74 | [410](https://en.wikisource.org/w/index.php?oldid=4443136) |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/34/) | 1 | 75 | [410](https://en.wikisource.org/w/index.php?oldid=4444288) |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/35/) | 3 | 76–78 | [411](https://en.wikisource.org/w/index.php?oldid=4444317) |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/36/) | 1 | 79 | [411–412](https://en.wikisource.org/w/index.php?oldid=4445861) |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/37/) | 1 | 79 | [412](https://en.wikisource.org/w/index.php?oldid=4445862) |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/38/) | 5 | 80–83 | [412–413](https://en.wikisource.org/w/index.php?oldid=4447626) |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/39/) | 1 | 84 | [414](https://en.wikisource.org/w/index.php?oldid=4449775) |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/40/) | 2 | 85–86 | [414](https://en.wikisource.org/w/index.php?oldid=4449776) |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/41/) | 2 | 87–88 | [415](https://en.wikisource.org/w/index.php?oldid=4451134) |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/42/) | 2 | 89–90 | [415](https://en.wikisource.org/w/index.php?oldid=4451135) |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/43/) | 1 | 91 | [416](https://en.wikisource.org/w/index.php?oldid=4453391) |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/44/) | 1 | 92 | [416](https://en.wikisource.org/w/index.php?oldid=4454702) |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/45/) | 2 | 93–94 | [416–417](https://en.wikisource.org/w/index.php?oldid=4454705) |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/46/) | 3 | 94–96 | [417–418](https://en.wikisource.org/w/index.php?oldid=4455049) |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/47/) | 2 | 97–98 | [418](https://en.wikisource.org/w/index.php?oldid=4459070) |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/48/) | 2 | 99–100 | [418–419](https://en.wikisource.org/w/index.php?oldid=4459073) |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/49/) | 2 | 101–103 | [419](https://en.wikisource.org/w/index.php?oldid=4459074) |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/50/) | 9 | 103–109 | [419–421](https://en.wikisource.org/w/index.php?oldid=4464876) |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/51/) | 1 | 110 | [421–422](https://en.wikisource.org/w/index.php?oldid=4466381) |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/52/) | 2 | 111–112 | [422](https://en.wikisource.org/w/index.php?oldid=4466382) |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/53/) | 7 | 113–117 | [423–424](https://en.wikisource.org/w/index.php?oldid=4470859) |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/54/) | 2 | 118–119 | [424–425](https://en.wikisource.org/w/index.php?oldid=4472815) |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/55/) | 1 | 120 | [425](https://en.wikisource.org/w/index.php?oldid=4472817) |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/56/) | 8 | 121–125 | [425–427](https://en.wikisource.org/w/index.php?oldid=4474820) |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/57/) | 2 | 126–128 | [427](https://en.wikisource.org/w/index.php?oldid=4474821) |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/58/) | 2 | 128–129 | [427–428](https://en.wikisource.org/w/index.php?oldid=4476782) |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/59/) | 1 | 130 | [428](https://en.wikisource.org/w/index.php?oldid=4476785) |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/60/) | 7 | 131–135 | [428–430](https://en.wikisource.org/w/index.php?oldid=4481857) |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/61/) | 2 | 135–136 | [430](https://en.wikisource.org/w/index.php?oldid=4481861) |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/62/) | 1 | 137 | [430–431](https://en.wikisource.org/w/index.php?oldid=4483856) |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/63/) | 1 | 138 | [431](https://en.wikisource.org/w/index.php?oldid=4483857) |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/64/) | 2 | 139–140 | [431–432](https://en.wikisource.org/w/index.php?oldid=4485246) |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/65/) | 3 | 140–142 | [432](https://en.wikisource.org/w/index.php?oldid=4485248) |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/66/) | 1 | 142–143 | [432–433](https://en.wikisource.org/w/index.php?oldid=4487168) |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/67/) | 1 | 143 | [433](https://en.wikisource.org/w/index.php?oldid=4487169) |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/68/) | 3 | 144–146 | [433–434](https://en.wikisource.org/w/index.php?oldid=4490659) |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/69/) | 1 | 146–147 | [434](https://en.wikisource.org/w/index.php?oldid=4490660) |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/70/) | 5 | 147–150 | [434–435](https://en.wikisource.org/w/index.php?oldid=4492583) |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/71/) | 1 | 151 | [435–436](https://en.wikisource.org/w/index.php?oldid=4493848) |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/72/) | 3 | 151–154 | [436](https://en.wikisource.org/w/index.php?oldid=4493849) |
| [73](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/73/) | 11 | 155–164 | [436–439](https://en.wikisource.org/w/index.php?oldid=4498829) |
| [74](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/74/) | 4 | 165–167 | [439–440](https://en.wikisource.org/w/index.php?oldid=4499704) |
| [75](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/75/) | 2 | 168–169 | [440–441](https://en.wikisource.org/w/index.php?oldid=4500913) |
| [76](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/76/) | 6 | 170–173 | [441–443](https://en.wikisource.org/w/index.php?oldid=4503728) |
| [77](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/77/) | 3 | 174–176 | [443](https://en.wikisource.org/w/index.php?oldid=4503731) |
| [78](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/78/) | 2 | 176–177 | [444](https://en.wikisource.org/w/index.php?oldid=4505669) |
| [79](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/79/) | 4 | 178–181 | [444–445](https://en.wikisource.org/w/index.php?oldid=4506613) |
| [80](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/80/) | 4 | 182–185 | [445–446](https://en.wikisource.org/w/index.php?oldid=4507869) |
| [81](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/81/) | 6 | 185–190 | [446–448](https://en.wikisource.org/w/index.php?oldid=4514132) |
| [82](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/82/) | 6 | 191–195 | [448–449](https://en.wikisource.org/w/index.php?oldid=4515109) |
| [83](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/83/) | 4 | 196–199 | [449–451](https://en.wikisource.org/w/index.php?oldid=4517711) |
| [84](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/84/) | 3 | 199–201 | [451](https://en.wikisource.org/w/index.php?oldid=4517712) |
| [85](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/85/) | 1 | 202–203 | [452](https://en.wikisource.org/w/index.php?oldid=4519564) |
| [86](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/86/) | 1 | 203–204 | [452](https://en.wikisource.org/w/index.php?oldid=4519565) |
| [87](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/87/) | 1 | 204–205 | [452–453](https://en.wikisource.org/w/index.php?oldid=4520401) |
| [88](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/88/) | 1 | 205 | [453](https://en.wikisource.org/w/index.php?oldid=4520402) |
| [89](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/89/) | 4 | 206–208 | [453–454](https://en.wikisource.org/w/index.php?oldid=4521477) |
| [90](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/90/) | 3 | 209–211 | [454–455](https://en.wikisource.org/w/index.php?oldid=4523749) |
| [91](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/91/) | 1 | 212 | [455](https://en.wikisource.org/w/index.php?oldid=4523754) |
| [92](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/92/) | 1 | 213 | [456](https://en.wikisource.org/w/index.php?oldid=4527627) |
| [93](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/93/) | 1 | 214 | [456](https://en.wikisource.org/w/index.php?oldid=4527628) |
| [94](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/94/) | 1 | 214 | [456](https://en.wikisource.org/w/index.php?oldid=4527629) |
| [95](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/95/) | 3 | 215–217 | [457](https://en.wikisource.org/w/index.php?oldid=4528927) |
| [96](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/96/) | 1 | 217 | [457–458](https://en.wikisource.org/w/index.php?oldid=4533521) |
| [97](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/97/) | 8 | 218–224 | [458–460](https://en.wikisource.org/w/index.php?oldid=4533523) |
| [98](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/98/) | 1 | 224–225 | [460](https://en.wikisource.org/w/index.php?oldid=4533525) |
| [99](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/99/) | 1 | 225–226 | [460–461](https://en.wikisource.org/w/index.php?oldid=4536035) |
| [100](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/100/) | 1 | 226 | [461](https://en.wikisource.org/w/index.php?oldid=4536036) |
| [101](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/101/) | 1 | 227 | [461](https://en.wikisource.org/w/index.php?oldid=4536037) |
| [102](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/102/) | 1 | 228 | [461–462](https://en.wikisource.org/w/index.php?oldid=4537503) |
| [103](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/103/) | 1 | 229 | [462](https://en.wikisource.org/w/index.php?oldid=4537505) |
| [104](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/104/) | 1 | 230 | [462](https://en.wikisource.org/w/index.php?oldid=4537506) |
| [105](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/105/) | 1 | 230–231 | [462–463](https://en.wikisource.org/w/index.php?oldid=4539574) |
| [106](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/106/) | 1 | 231–232 | [463](https://en.wikisource.org/w/index.php?oldid=4539575) |
| [107](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/107/) | 1 | 232 | [463](https://en.wikisource.org/w/index.php?oldid=4539577) |
| [108](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/108/) | 2 | 233–234 | [463–464](https://en.wikisource.org/w/index.php?oldid=4541465) |
| [109](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/109/) | 7 | 235–240 | [464–465](https://en.wikisource.org/w/index.php?oldid=4544194) |
| [110](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/110/) | 3 | 241–242 | [466](https://en.wikisource.org/w/index.php?oldid=4548725) |
| [111](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/111/) | 1 | 243 | [467](https://en.wikisource.org/w/index.php?oldid=4549729) |
| [112](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/112/) | 2 | 244 | [467](https://en.wikisource.org/w/index.php?oldid=4549730) |
| [113](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/113/) | 2 | 245–246 | [467–468](https://en.wikisource.org/w/index.php?oldid=4549732) |
| [114](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/114/) | 2 | 246–247 | [468](https://en.wikisource.org/w/index.php?oldid=4549733) |
| [115](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/115/) | 4 | 248–250 | [468–469](https://en.wikisource.org/w/index.php?oldid=4551222) |
| [116](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/116/) | 2 | 251–252 | [469–470](https://en.wikisource.org/w/index.php?oldid=4552751) |
| [117](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/117/) | 1 | 252–253 | [470](https://en.wikisource.org/w/index.php?oldid=4552753) |
| [118](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/118/) | 1 | 254 | [470](https://en.wikisource.org/w/index.php?oldid=7491364) |

## Translation pages for kanda 8

These 10 suktas contain 259 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1916 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%208.%20%20Trivedi%2C%20kshemakaran%20das.%201916.%20sanskrit.%20Vaidik%20sahitya.%20223%20pgs.%22.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/8/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to each hymn revision in [Whitney–Lanman, Book VIII](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_VIII).

Trivedi prints a joint Hindi gloss for each of the pairs 8.6.1–2, 8.7.18–19, 8.10.14–15 and 8.10.16–17. Each pair retains its joint gloss. Sukta 8.10 maps 67 numbered Hindi units in six *paryāyas* to 33 API mantras by their Sanskrit wording. The source numbers are kept inside the glosses. For 8.4.7–9, see the complete [second-volume scan, PDF pp. 942–944](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-2.pdf#page=942), which includes printed pp. 1840–1841 missing from the individual kanda scan.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/1/) | 21 | 6–22 | [472–475](https://en.wikisource.org/w/index.php?oldid=4812033) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/2/) | 28 | 23–45 | [475–481](https://en.wikisource.org/w/index.php?oldid=4818560) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/) | 26 | 46–66 | [481–486](https://en.wikisource.org/w/index.php?oldid=4833945) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/4/) | 25 | 67–86 | [486–490](https://en.wikisource.org/w/index.php?oldid=4846100) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/5/) | 22 | 87–102 | [490–493](https://en.wikisource.org/w/index.php?oldid=4849647) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/6/) | 26 | 103–123 | [493–498](https://en.wikisource.org/w/index.php?oldid=4857746) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/7/) | 28 | 124–142 | [498–502](https://en.wikisource.org/w/index.php?oldid=4865787) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/8/) | 24 | 143–159 | [502–507](https://en.wikisource.org/w/index.php?oldid=6378208) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/9/) | 26 | 160–184 | [507–511](https://en.wikisource.org/w/index.php?oldid=6399608) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/10/) | 33 | 185–215 | [511–516](https://en.wikisource.org/w/index.php?oldid=6410145) |

## Translation pages for kanda 9

These 10 suktas contain 302 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1917 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%209.%20%20Trivedi%2C%20kshemakarandas.%201917.%20sanskrit.%20Veda.%20233%20pgs.%22.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/9/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to each hymn revision in [Whitney–Lanman, Book IX](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_IX).

Sukta 9.6 maps 73 Hindi units in six *paryāyas* to 62 API mantras. Trivedi’s joint glosses are retained at 9.6.16–17, 21–22, 51–52 and 60–61, and at 9.7.20–21. The translations at 9.6.56–59 follow the readings of their respective editions. For 9.6.43–54 the English was checked against [printed pp. 544–545 in a second scan](https://archive.org/details/in.ernet.dli.2015.279646/page/n78/mode/2up). The main scan repeats pp. 542–543 there. The Hindi of 9.3.25 ends before the note about the *Saṃskāravidhi*.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/1/) | 24 | 7–24 | [517–521](https://en.wikisource.org/w/index.php?oldid=6502704) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/2/) | 25 | 25–42 | [521–525](https://en.wikisource.org/w/index.php?oldid=6508111) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/3/) | 31 | 43–62 | [525–529](https://en.wikisource.org/w/index.php?oldid=6604252) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/4/) | 24 | 63–81 | [529–532](https://en.wikisource.org/w/index.php?oldid=6612024) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/5/) | 38 | 82–113 | [533–538](https://en.wikisource.org/w/index.php?oldid=6612025) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/6/) | 62 | 114–147 | [539–546](https://en.wikisource.org/w/index.php?oldid=6638812) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/7/) | 26 | 148–159 | [547–549](https://en.wikisource.org/w/index.php?oldid=6643902) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/8/) | 22 | 160–169 | [549–552](https://en.wikisource.org/w/index.php?oldid=6650952) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/9/) | 22 | 170–195 | [552–556](https://en.wikisource.org/w/index.php?oldid=6661672) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/10/) | 28 | 196–224 | [556–561](https://en.wikisource.org/w/index.php?oldid=6677602) |

## Translation pages for kanda 10

These 10 suktas contain 350 mantras. The Hindi column counts PDF pages, including front matter, in [Trivedi’s 1917 scan](https://archive.org/download/AtharvaVedaBhashyamTrivediKshemakarandas/%22Atharva%20veda%20bhashyam%20kANDa%2010.%20%20Trivedi%2C%20kshemakarandas.%201917.%20sanskrit.%20Veda.%20247%20pgs.%22.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/10/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to each hymn revision in [Whitney–Lanman, Book X](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_X).

For 10.1.18–19 the digital Hindi transcription presents two consecutively numbered translations together. The API separates them at Trivedi’s printed end of verse 18.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/1/) | 32 | 6–27 | [562–567](https://en.wikisource.org/w/index.php?oldid=6689859) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/2/) | 33 | 28–51 | [567–572](https://en.wikisource.org/w/index.php?oldid=6722703) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/3/) | 25 | 52–66 | [572–575](https://en.wikisource.org/w/index.php?oldid=6724937) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/4/) | 26 | 67–84 | [575–579](https://en.wikisource.org/w/index.php?oldid=6740030) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/5/) | 50 | 84–111 | [579–585](https://en.wikisource.org/w/index.php?oldid=6744507) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/6/) | 35 | 112–133 | [585–589](https://en.wikisource.org/w/index.php?oldid=6749686) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/7/) | 44 | 134–165 | [589–595](https://en.wikisource.org/w/index.php?oldid=6756344) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/8/) | 44 | 166–199 | [595–601](https://en.wikisource.org/w/index.php?oldid=6774189) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/9/) | 27 | 200–216 | [602–605](https://en.wikisource.org/w/index.php?oldid=6776764) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/10/) | 34 | 217–239 | [605–609](https://en.wikisource.org/w/index.php?oldid=6779724) |

## Translation pages for kanda 11

These 10 suktas contain 313 mantras. The Hindi page numbers refer to [Trivedi’s 1917 scan](https://archive.org/download/in.ernet.dli.2015.344199/2015.344199.Atharvaveda-Bhashyam.pdf), including front matter. [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/11/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to individual revisions of [Whitney–Lanman, Book XI](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XI).

Trivedi gives a joint gloss for 11.3.23–24. Both records retain it. His reading at 11.3.23 and Whitney’s differ from the API’s Sanskrit incipit. The Hindi of 11.2.18 is transcribed from the word gloss on [printed p. 2486, PDF p. 53 in a second copy](https://archive.org/details/in.ernet.dli.2015.483206/page/n52/mode/1up).

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/1/) | 37 | 4–37 | [612–619](https://en.wikisource.org/w/index.php?oldid=6789288) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/2/) | 31 | 38–61 | [620–625](https://en.wikisource.org/w/index.php?oldid=6797623) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/3/) | 56 | 62–103 | [625–632](https://en.wikisource.org/w/index.php?oldid=6809384) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/4/) | 26 | 104–121 | [632–635](https://en.wikisource.org/w/index.php?oldid=6815604) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/5/) | 26 | 122–143 | [636–640](https://en.wikisource.org/w/index.php?oldid=6822634) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/6/) | 23 | 144–158 | [640–643](https://en.wikisource.org/w/index.php?oldid=6823714) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/7/) | 27 | 158–177 | [643–647](https://en.wikisource.org/w/index.php?oldid=6827140) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/8/) | 34 | 178–203 | [647–651](https://en.wikisource.org/w/index.php?oldid=6832554) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/9/) | 26 | 204–224 | [651–655](https://en.wikisource.org/w/index.php?oldid=6835800) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/10/) | 27 | 224–243 | [655–659](https://en.wikisource.org/w/index.php?oldid=6838772) |

## Translation pages for kanda 12

These 5 suktas contain 304 mantras. The Hindi page numbers refer to [Trivedi’s 1918 scan](https://archive.org/download/in.ernet.dli.2015.483207/2015.483207.Atharvved-Bhashyam.pdf), including front matter. [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/12/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to individual revisions of [Whitney–Lanman, Book XII](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XII).

At 12.5.1 the Hindi ends with the translation before the Sanskrit grammatical notes. Whitney’s notes following 12.4.53 are excluded.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/1/) | 63 | 5–56 | [660–672](https://en.wikisource.org/w/index.php?oldid=6912107) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/2/) | 55 | 57–99 | [672–682](https://en.wikisource.org/w/index.php?oldid=6862972) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/3/) | 60 | 100–151 | [682–693](https://en.wikisource.org/w/index.php?oldid=6882155) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/4/) | 53 | 152–189 | [693–701](https://en.wikisource.org/w/index.php?oldid=6894987) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/5/) | 73 | 190–221 | [701–707](https://en.wikisource.org/w/index.php?oldid=6899954) |

## Translation pages for kanda 13

These 4 suktas contain 188 mantras. The Hindi page numbers refer to [Trivedi’s 1918 scan](https://archive.org/download/in.ernet.dli.2015.344205/2015.344205.Atharved-Bhashyam.pdf), including front matter. [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/13/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to individual revisions of [Whitney–Lanman, Book XIII](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XIII).

In 13.4, Trivedi gives joint glosses for verses 41–42, 48–49 and 55–56. Both records in each pair carry the shared gloss. For verse 49 the joint translation was taken from the printed text of verses 48–49. At 13.4.15 the translation ends before the separate commentary on verses 14–15.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/1/) | 60 | 5–51 | [709–719](https://en.wikisource.org/w/index.php?oldid=6912108) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/2/) | 46 | 52–89 | [719–727](https://en.wikisource.org/w/index.php?oldid=6918046) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/3/) | 26 | 90–111 | [727–731](https://en.wikisource.org/w/index.php?oldid=6920677) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/4/) | 56 | 112–134 | [732–737](https://en.wikisource.org/w/index.php?oldid=6926740) |

## Translation pages for kanda 14

These 2 suktas contain 139 mantras. The Hindi page numbers refer to [Trivedi’s 1918 scan](https://archive.org/download/in.ernet.dli.2015.344206/2015.344206.Atharved-Bhashyam.pdf), including front matter. [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/14/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to individual revisions of [Whitney–Lanman, Book XIV](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XIV).

Trivedi gives two interpretations at 14.2.3 and 14.2.4. Both are retained.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/) | 64 | 4–55 | [740–753](https://en.wikisource.org/w/index.php?oldid=7014110) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/2/) | 75 | 56–113 | [753–768](https://en.wikisource.org/w/index.php?oldid=7036488) |

## Translation pages for kanda 15

These 18 suktas contain 220 mantras. The Hindi page numbers refer to [Trivedi’s 1918 scan](https://archive.org/download/in.ernet.dli.2015.344204/2015.344204.Atharved-Bhashyam.pdf), including front matter. [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/15/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to individual revisions of [Whitney–Lanman, Book XV](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XV).

The API’s numbered passages follow the shorter Sanskrit divisions. Whitney’s internal numbers identify the passages within his longer paragraphs in sections 2, 4–6 and 13–14. In 15.2 and 15.5, clauses crossing a printed division have been moved to the corresponding Sanskrit passage. The bracketed Hindi refrain at 15.2.4, 12, 18 and 24 supplies the API’s repeated “who knows thus” from the parallel passage. Trivedi’s Hindi gloss for 15.5.5 comes from PDF p. 38. At 15.13.14 and 15.14.9 the English opening words follow printed p. 788.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/1/) | 8 | 4–8 | [773](https://en.wikisource.org/w/index.php?oldid=7048410) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/2/) | 28 | 9–24 | [773–776](https://en.wikisource.org/w/index.php?oldid=7049957) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/3/) | 11 | 25–29 | [776–777](https://en.wikisource.org/w/index.php?oldid=7049958) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/4/) | 18 | 30–36 | [777–778](https://en.wikisource.org/w/index.php?oldid=7051511) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/5/) | 16 | 37–42 | [778–780](https://en.wikisource.org/w/index.php?oldid=7052614) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/6/) | 26 | 43–53 | [780–781](https://en.wikisource.org/w/index.php?oldid=7052615) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/7/) | 5 | 53–56 | [781–782](https://en.wikisource.org/w/index.php?oldid=7064874) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/8/) | 3 | 57–58 | [782](https://en.wikisource.org/w/index.php?oldid=7064873) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/9/) | 3 | 58–59 | [783](https://en.wikisource.org/w/index.php?oldid=7064876) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/10/) | 11 | 60–64 | [783–784](https://en.wikisource.org/w/index.php?oldid=7065973) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/11/) | 11 | 65–67 | [784–785](https://en.wikisource.org/w/index.php?oldid=7065974) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/12/) | 11 | 68–71 | [785–786](https://en.wikisource.org/w/index.php?oldid=7067172) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/13/) | 14 | 72–76 | [786–788](https://en.wikisource.org/w/index.php?oldid=7068230) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/14/) | 24 | 77–86 | [788–789](https://en.wikisource.org/w/index.php?oldid=7068231) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/15/) | 9 | 86–90 | [789–790](https://en.wikisource.org/w/index.php?oldid=7069010) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/16/) | 7 | 91–93 | [790](https://en.wikisource.org/w/index.php?oldid=7069012) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/17/) | 10 | 94–98 | [791](https://en.wikisource.org/w/index.php?oldid=7069013) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/18/) | 5 | 99–101 | [791](https://en.wikisource.org/w/index.php?oldid=7069015) |

## Translation pages for kanda 16

These 9 suktas contain 103 mantras. The Hindi page numbers refer to [Trivedi’s 1918 scan](https://archive.org/download/in.ernet.dli.2015.344208/2015.344208.Atharved-Bhashyam.pdf), including front matter. [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/16/1/0/1) transcribes his Hindi gloss. The English column gives printed pages and links to individual revisions of [Whitney–Lanman, Book XVI](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XVI).

Whitney’s internal verse numbers are used in sections 5 and 8. At 16.8.32 the API repeats the Sanskrit of 16.8.3, *sa grāhyāḥ pāśān mā moci*, with different accentuation. Both translations therefore follow the wording of 16.8.3. Trivedi and Whitney print a different reading at 16.8.32, referring to the fetter of death. At 16.6.9 Trivedi explicitly supplies the verb from 16.6.7.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/1/) | 13 | 4–9 | [794–795](https://en.wikisource.org/w/index.php?oldid=7079059) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/2/) | 6 | 10–12 | [795–796](https://en.wikisource.org/w/index.php?oldid=7079060) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/3/) | 6 | 12–15 | [796–797](https://en.wikisource.org/w/index.php?oldid=7080273) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/4/) | 7 | 16–19 | [797](https://en.wikisource.org/w/index.php?oldid=7080275) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/5/) | 10 | 20–23 | [798](https://en.wikisource.org/w/index.php?oldid=7080276) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/6/) | 11 | 23–28 | [798–800](https://en.wikisource.org/w/index.php?oldid=7081091) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/7/) | 13 | 29–34 | [800–801](https://en.wikisource.org/w/index.php?oldid=7085699) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/8/) | 33 | 35–44 | [801–803](https://en.wikisource.org/w/index.php?oldid=7086621) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/9/) | 4 | 44–46 | [803–804](https://en.wikisource.org/w/index.php?oldid=7086622) |

## Translation pages for kanda 17

These 1 suktas contain 30 mantras. Hindi references count PDF pages, including the front matter, in [Trivedi’s scan](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-7.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/17/1/0/1) transcribes his Hindi gloss. English references give printed pages in [Whitney–Lanman, Book XVII](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XVII).

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/17/1/) | 30 | [424–448](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-7.pdf#page=424) | [806–812](https://en.wikisource.org/w/index.php?oldid=7090690) |

## Translation pages for kanda 18

These 4 suktas contain 283 mantras. Hindi references count PDF pages, including the front matter, in [Trivedi’s scan](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-7.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/1) transcribes his Hindi gloss. English references give printed pages in [Whitney–Lanman, Book XVIII](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XVIII).

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/) | 61 | [464–516](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-7.pdf#page=464) | [815–830](https://en.wikisource.org/w/index.php?oldid=7105505) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/2/) | 60 | [517–565](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-7.pdf#page=517) | [830–846](https://en.wikisource.org/w/index.php?oldid=7392896) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/3/) | 73 | [566–627](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-7.pdf#page=566) | [846–869](https://en.wikisource.org/w/index.php?oldid=7473582) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/4/) | 89 | [628–691](https://shaivamfiles.fra1.cdn.digitaloceanspaces.com/sanskrit/ssk-veda-atharva-veda-hindi-bhashya-kshemkarana-das-trivedi-7.pdf#page=628) | [869–894](https://en.wikisource.org/w/index.php?oldid=7799238) |

## Translation pages for kanda 19

These 72 suktas contain 453 mantras. Hindi references count PDF pages, including the front matter, in [Trivedi’s scan](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/19/1/0/1) transcribes his Hindi gloss. English references give printed pages in [Whitney–Lanman, Book XIX](https://en.wikisource.org/wiki/Atharva-Veda_Samhita/Book_XIX).

The Hindi for 19.36.1–2 is aligned by its Sanskrit opening. Whitney’s divisions at 19.38, 47, 49, 54, 55 and 57 are reconciled with the API by matching the text across verse boundaries.

| Sukta | Mantras | Trivedi, PDF pages | Whitney–Lanman, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/1/) | 3 | [10–12](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=10) | [898–899](https://en.wikisource.org/w/index.php?oldid=7996236) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/2/) | 5 | [13–16](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=13) | [899–900](https://en.wikisource.org/w/index.php?oldid=7996245) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/3/) | 4 | [17–19](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=17) | [900–901](https://en.wikisource.org/w/index.php?oldid=8066555) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/4/) | 4 | [20–23](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=20) | [901–902](https://en.wikisource.org/w/index.php?oldid=8066567) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/5/) | 1 | [24](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=24) | [902](https://en.wikisource.org/w/index.php?oldid=8066584) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/6/) | 16 | [25–39](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=25) | [902–906](https://en.wikisource.org/w/index.php?oldid=8214632) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/7/) | 5 | [40–46](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=40) | [906–909](https://en.wikisource.org/w/index.php?oldid=8785269) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/8/) | 7 | [47–53](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=47) | [909–911](https://en.wikisource.org/w/index.php?oldid=8785278) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/9/) | 14 | [53–65](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=53) | [912–915](https://en.wikisource.org/w/index.php?oldid=8798808) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/10/) | 10 | [66–74](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=66) | [915–916](https://en.wikisource.org/w/index.php?oldid=8798810) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/11/) | 6 | [75–80](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=75) | [917–918](https://en.wikisource.org/w/index.php?oldid=8800217) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/12/) | 1 | [80–81](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=80) | [918](https://en.wikisource.org/w/index.php?oldid=8800219) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/13/) | 11 | [81–90](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=81) | [918–921](https://en.wikisource.org/w/index.php?oldid=8806196) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/14/) | 1 | [91](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=91) | [921](https://en.wikisource.org/w/index.php?oldid=8806197) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/15/) | 6 | [92–96](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=92) | [921–923](https://en.wikisource.org/w/index.php?oldid=8808622) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/16/) | 2 | [97–98](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=97) | [923–924](https://en.wikisource.org/w/index.php?oldid=8808623) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/17/) | 10 | [99–105](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=99) | [924–925](https://en.wikisource.org/w/index.php?oldid=8811752) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/18/) | 10 | [106–111](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=106) | [925–926](https://en.wikisource.org/w/index.php?oldid=8811755) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/19/) | 11 | [111–117](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=111) | [926–927](https://en.wikisource.org/w/index.php?oldid=8816194) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/20/) | 4 | [117–120](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=117) | [927–928](https://en.wikisource.org/w/index.php?oldid=8816195) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/21/) | 1 | [120–121](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=120) | [928–929](https://en.wikisource.org/w/index.php?oldid=8817870) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/22/) | 21 | [122–127](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=122) | [929–931](https://en.wikisource.org/w/index.php?oldid=8865124) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/23/) | 30 | [127–136](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=127) | [931–934](https://en.wikisource.org/w/index.php?oldid=8876330) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/24/) | 8 | [136–142](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=136) | [934–936](https://en.wikisource.org/w/index.php?oldid=8878194) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/25/) | 1 | [142–143](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=142) | [936](https://en.wikisource.org/w/index.php?oldid=8878195) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/26/) | 4 | [143–146](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=143) | [936–937](https://en.wikisource.org/w/index.php?oldid=8878196) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/27/) | 15 | [147–157](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=147) | [937–941](https://en.wikisource.org/w/index.php?oldid=8888769) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/28/) | 10 | [157–164](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=157) | [941–942](https://en.wikisource.org/w/index.php?oldid=8892587) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/29/) | 9 | [164–167](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=164) | [942–943](https://en.wikisource.org/w/index.php?oldid=9618518) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/30/) | 5 | [167–170](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=167) | [943–944](https://en.wikisource.org/w/index.php?oldid=8895157) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/31/) | 14 | [171–181](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=171) | [944–947](https://en.wikisource.org/w/index.php?oldid=8899393) |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/32/) | 10 | [181–188](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=181) | [947–949](https://en.wikisource.org/w/index.php?oldid=8906921) |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/33/) | 5 | [188–192](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=188) | [949–950](https://en.wikisource.org/w/index.php?oldid=8916146) |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/34/) | 10 | [193–199](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=193) | [950–953](https://en.wikisource.org/w/index.php?oldid=8917932) |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/35/) | 5 | [200–203](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=200) | [953–954](https://en.wikisource.org/w/index.php?oldid=8919032) |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/36/) | 6 | [204–207](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=204) | [955–956](https://en.wikisource.org/w/index.php?oldid=8922651) |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/37/) | 4 | [208–210](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=208) | [956–957](https://en.wikisource.org/w/index.php?oldid=8922653) |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/38/) | 3 | [211–212](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=211) | [957–958](https://en.wikisource.org/w/index.php?oldid=8924570) |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/39/) | 10 | [212–220](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=212) | [958–961](https://en.wikisource.org/w/index.php?oldid=8927737) |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/40/) | 4 | [220–223](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=220) | [961–963](https://en.wikisource.org/w/index.php?oldid=8931237) |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/41/) | 1 | [223–224](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=223) | [963](https://en.wikisource.org/w/index.php?oldid=8931239) |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/42/) | 4 | [224–227](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=224) | [963–965](https://en.wikisource.org/w/index.php?oldid=8932555) |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/43/) | 8 | [227–232](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=227) | [965–966](https://en.wikisource.org/w/index.php?oldid=8934113) |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/44/) | 10 | [232–239](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=232) | [966–968](https://en.wikisource.org/w/index.php?oldid=8936338) |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/45/) | 10 | [239–245](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=239) | [969–972](https://en.wikisource.org/w/index.php?oldid=8946917) |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/46/) | 7 | [246–251](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=246) | [972–974](https://en.wikisource.org/w/index.php?oldid=8948757) |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/47/) | 9 | [252–258](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=252) | [974–977](https://en.wikisource.org/w/index.php?oldid=8951129) |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/48/) | 6 | [258–262](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=258) | [977–978](https://en.wikisource.org/w/index.php?oldid=8954578) |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/49/) | 10 | [262–272](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=262) | [978–983](https://en.wikisource.org/w/index.php?oldid=8958785) |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/50/) | 7 | [273–276](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=273) | [983–985](https://en.wikisource.org/w/index.php?oldid=8960117) |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/51/) | 2 | [277–278](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=277) | [985](https://en.wikisource.org/w/index.php?oldid=8960118) |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/52/) | 5 | [279–282](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=279) | [985–987](https://en.wikisource.org/w/index.php?oldid=8962383) |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/53/) | 10 | [282–289](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=282) | [987–989](https://en.wikisource.org/w/index.php?oldid=8964162) |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/54/) | 5 | [290–293](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=290) | [989–991](https://en.wikisource.org/w/index.php?oldid=8965732) |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/55/) | 6 | [293–298](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=293) | [991–993](https://en.wikisource.org/w/index.php?oldid=8968445) |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/56/) | 6 | [298–303](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=298) | [993–996](https://en.wikisource.org/w/index.php?oldid=8974764) |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/57/) | 5 | [303–307](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=303) | [996–998](https://en.wikisource.org/w/index.php?oldid=8974762) |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/58/) | 6 | [308–312](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=308) | [998–1000](https://en.wikisource.org/w/index.php?oldid=8976423) |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/59/) | 3 | [313–314](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=313) | [1000–1001](https://en.wikisource.org/w/index.php?oldid=8976424) |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/60/) | 2 | [315–316](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=315) | [1001–1002](https://en.wikisource.org/w/index.php?oldid=8978321) |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/61/) | 1 | [316–317](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=316) | [1002](https://en.wikisource.org/w/index.php?oldid=8978323) |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/62/) | 1 | [317](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=317) | [1003](https://en.wikisource.org/w/index.php?oldid=8978326) |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/63/) | 1 | [318–319](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=318) | [1003](https://en.wikisource.org/w/index.php?oldid=8978327) |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/64/) | 4 | [319–321](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=319) | [1003–1004](https://en.wikisource.org/w/index.php?oldid=8979918) |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/65/) | 1 | [322–323](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=322) | [1005](https://en.wikisource.org/w/index.php?oldid=8981310) |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/66/) | 1 | [323–324](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=323) | [1005](https://en.wikisource.org/w/index.php?oldid=8981312) |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/67/) | 8 | [324–325](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=324) | [1005–1006](https://en.wikisource.org/w/index.php?oldid=8981313) |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/68/) | 1 | [326](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=326) | [1006–1007](https://en.wikisource.org/w/index.php?oldid=8983195) |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/69/) | 4 | [326–327](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=326) | [1007–1008](https://en.wikisource.org/w/index.php?oldid=8983196) |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/70/) | 1 | [328](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=328) | [1008](https://en.wikisource.org/w/index.php?oldid=8979921) |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/71/) | 1 | [328–329](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=328) | [1008](https://en.wikisource.org/w/index.php?oldid=8979922) |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/72/) | 1 | [329](https://archive.org/download/in.ernet.dli.2015.344200/2015.344200.Atharvaveda-Bhashyam.pdf#page=329) | [1009](https://en.wikisource.org/w/index.php?oldid=8983198) |

## Translation pages for kanda 20

These 143 suktas contain 959 mantras. Hindi references count PDF pages, including the front matter, in [Trivedi’s scan](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf). [Ved Portal](https://www.xn--j2b3a4c.com/atharvaveda/20/1/0/1) transcribes his Hindi gloss. English references give printed pages in [Griffith, volume II](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf).

Griffith sometimes refers readers to an earlier hymn. The API supplies the repeated translation at its new location. In 20.3.2 the final clause is translated from Sanskrit, as is 20.6.9. At 20.96.19–20 and 23–24 the English follows the parallel at 2.33.3–4 and 6–7 in Whitney. Trivedi omits the Sanskrit at 20.96.22. Both languages there are project translations and retain the uncertain anatomical term *vanaṃkaraṇa*. His Hindi numbered 22–24 belongs to API 20.96.23–25. In 20.129–132 Griffith’s lines are divided at the corresponding Sanskrit boundaries. The English for 20.133–134 and 20.135.1–5 follows Trivedi’s Hindi interpretation. The English for 20.126.16–17 and 20.136 translates Griffith’s Latin in Appendix I, pp. 455–457.

| Sukta | Mantras | Trivedi, PDF pages | Griffith, printed pages |
| --- | ---: | ---: | ---: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/1/) | 3 | [22–24](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=22) | [321](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=329) |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/2/) | 4 | [24–26](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=24) | [321–322](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=329) |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/3/) | 3 | [27–28](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=27) | [322](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=330) |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/4/) | 3 | [29–30](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=29) | [322](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=330) |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/5/) | 7 | [31–35](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=31) | [323](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=331) |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/6/) | 9 | [35–40](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=35) | [324](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=332) |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/) | 4 | [41–43](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=41) | [324–325](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=332) |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/8/) | 3 | [44–46](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=44) | [325](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=333) |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/9/) | 4 | [47–50](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=47) | [325–326](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=333) |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/10/) | 2 | [50–51](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=50) | [326](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=334) |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/11/) | 11 | [52–61](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=52) | [326–328](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=334) |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/12/) | 7 | [62–68](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=62) | [328–329](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=336) |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/13/) | 4 | [69–72](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=69) | [329–330](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=337) |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/14/) | 4 | [73–76](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=73) | [330](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=338) |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/15/) | 6 | [76–81](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=76) | [330–331](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=338) |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/) | 12 | [82–93](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=82) | [332–333](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=340) |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/) | 12 | [93–103](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=93) | [334–335](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=342) |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/18/) | 6 | [104–107](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=104) | [335–336](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=343) |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/19/) | 7 | [108–111](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=108) | [336](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=344) |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/20/) | 7 | [112–115](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=112) | [337](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=345) |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/21/) | 11 | [116–126](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=116) | [337–339](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=345) |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/22/) | 6 | [127–130](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=127) | [340](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=348) |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/23/) | 9 | [131–136](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=131) | [340–341](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=348) |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/24/) | 9 | [137–142](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=137) | [341–342](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=349) |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/25/) | 7 | [142–149](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=142) | [342–343](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=350) |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/26/) | 6 | [149–153](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=149) | [343–344](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=351) |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/27/) | 6 | [154–157](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=154) | [344–345](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=352) |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/28/) | 4 | [157–159](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=157) | [345](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=353) |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/29/) | 5 | [160–163](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=160) | [345–346](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=353) |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/) | 5 | [163–168](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=163) | [346–347](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=354) |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/31/) | 5 | [168–173](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=168) | [347–348](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=355) |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/32/) | 3 | [173–175](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=173) | [348](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=356) |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/33/) | 3 | [176–178](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=176) | [349](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=357) |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/34/) | 18 | [179–195](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=179) | [349–352](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=357) |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/35/) | 16 | [196–212](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=196) | [352–356](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=360) |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/36/) | 11 | [213–222](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=213) | [356–357](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=364) |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/37/) | 11 | [223–232](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=223) | [358–359](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=366) |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/38/) | 6 | [233–236](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=233) | [360](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=368) |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/39/) | 5 | [237–239](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=237) | [360–361](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=368) |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/40/) | 3 | [239–241](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=239) | [361](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=369) |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/41/) | 3 | [241–243](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=241) | [362](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=370) |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/42/) | 3 | [244–245](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=244) | [363](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=371) |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/43/) | 3 | [246–247](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=246) | [363](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=371) |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/44/) | 3 | [248–249](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=248) | [364](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=372) |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/45/) | 3 | [250–251](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=250) | [364](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=372) |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/46/) | 3 | [252–253](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=252) | [364–365](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=372) |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/47/) | 21 | [254–263](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=254) | [365–367](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=373) |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/48/) | 6 | [264–268](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=264) | [367](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=375) |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/49/) | 7 | [268–274](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=268) | [368](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=376) |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/50/) | 2 | [275–276](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=275) | [369](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=377) |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/) | 4 | [277–279](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=277) | [369](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=377) |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/) | 3 | [280–282](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=280) | [370](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=378) |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/53/) | 3 | [283–284](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=283) | [370](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=378) |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/) | 3 | [285–287](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=285) | [370–371](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=378) |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/) | 3 | [288–290](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=288) | [371](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=379) |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/56/) | 6 | [290–295](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=290) | [371–372](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=379) |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/57/) | 16 | [295–303](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=295) | [372–374](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=380) |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/) | 4 | [304–307](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=304) | [374](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=382) |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/59/) | 4 | [307–310](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=307) | [375](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=383) |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/60/) | 6 | [310–313](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=310) | [375](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=383) |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/61/) | 6 | [314–317](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=314) | [376–377](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=384) |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/) | 10 | [318–323](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=318) | [377](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=385) |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/63/) | 9 | [324–329](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=324) | [377–378](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=385) |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/) | 6 | [330–333](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=330) | [378–379](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=386) |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/65/) | 3 | [334–335](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=334) | [379](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=387) |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/66/) | 3 | [336–338](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=336) | [379–380](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=387) |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/67/) | 7 | [339–346](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=339) | [380–381](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=388) |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/68/) | 12 | [347–353](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=347) | [382–383](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=390) |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/69/) | 12 | [354–360](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=354) | [383](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=391) |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/70/) | 20 | [361–372](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=361) | [384–386](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=392) |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/71/) | 16 | [373–382](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=373) | [386–387](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=394) |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/72/) | 3 | [383–387](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=383) | [387–388](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=395) |
| [73](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/) | 6 | [388–392](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=388) | [388–389](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=396) |
| [74](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/74/) | 7 | [393–396](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=393) | [389–390](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=397) |
| [75](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/75/) | 3 | [397–400](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=397) | [390–391](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=398) |
| [76](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/) | 8 | [401–408](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=401) | [391–392](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=399) |
| [77](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/77/) | 8 | [409–416](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=409) | [393–394](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=401) |
| [78](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/78/) | 3 | [416–418](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=416) | [394](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=402) |
| [79](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/79/) | 2 | [418–419](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=418) | [394–395](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=402) |
| [80](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/80/) | 2 | [420–421](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=420) | [395](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=403) |
| [81](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/81/) | 2 | [422–423](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=422) | [395](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=403) |
| [82](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/82/) | 2 | [423–425](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=423) | [395](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=403) |
| [83](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/83/) | 2 | [425–426](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=425) | [396](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=404) |
| [84](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/84/) | 3 | [427–428](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=427) | [396](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=404) |
| [85](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/85/) | 4 | [429–432](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=429) | [396–397](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=404) |
| [86](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/86/) | 1 | [432–433](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=432) | [397](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=405) |
| [87](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/87/) | 7 | [433–439](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=433) | [397–398](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=405) |
| [88](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/88/) | 6 | [439–445](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=439) | [398–399](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=406) |
| [89](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/) | 11 | [445–454](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=445) | [399–400](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=407) |
| [90](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/90/) | 3 | [454–457](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=454) | [401](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=409) |
| [91](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/) | 12 | [457–467](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=457) | [401–403](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=409) |
| [92](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/) | 21 | [468–483](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=468) | [403–406](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=411) |
| [93](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/) | 8 | [483–487](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=483) | [406–407](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=414) |
| [94](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/) | 11 | [488–497](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=488) | [407–409](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=415) |
| [95](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/) | 4 | [497–501](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=497) | [409–410](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=417) |
| [96](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/) | 25 | [502–517](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=502) | [410–412](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=418) |
| [97](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/97/) | 3 | [518–520](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=518) | [413](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=421) |
| [98](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/98/) | 2 | [521–522](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=521) | [413](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=421) |
| [99](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/99/) | 2 | [522–523](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=522) | [413–414](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=421) |
| [100](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/) | 3 | [524–525](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=524) | [414](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=422) |
| [101](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/101/) | 3 | [526–527](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=526) | [414](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=422) |
| [102](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/102/) | 3 | [527–529](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=527) | [415](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=423) |
| [103](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/103/) | 3 | [530–532](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=530) | [415](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=423) |
| [104](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/104/) | 4 | [532–535](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=532) | [415–416](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=423) |
| [105](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/) | 5 | [535–538](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=535) | [416](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=424) |
| [106](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/106/) | 3 | [539–540](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=539) | [417](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=425) |
| [107](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/107/) | 15 | [541–549](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=541) | [417–419](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=425) |
| [108](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/) | 3 | [550–551](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=550) | [420](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=428) |
| [109](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/109/) | 3 | [552–554](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=552) | [420](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=428) |
| [110](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/) | 3 | [555–556](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=555) | [421](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=429) |
| [111](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/111/) | 3 | [557–558](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=557) | [421](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=429) |
| [112](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/112/) | 3 | [558–560](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=558) | [421–422](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=429) |
| [113](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/113/) | 2 | [560–561](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=560) | [422](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=430) |
| [114](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/114/) | 2 | [562–563](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=562) | [422](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=430) |
| [115](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/115/) | 3 | [564–565](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=564) | [423](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=431) |
| [116](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/116/) | 2 | [565–566](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=565) | [423](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=431) |
| [117](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/117/) | 3 | [567–569](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=567) | [423–424](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=431) |
| [118](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/118/) | 4 | [569–572](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=569) | [424](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=432) |
| [119](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/119/) | 2 | [572–574](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=572) | [424](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=432) |
| [120](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/120/) | 2 | [574–575](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=574) | [425](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=433) |
| [121](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/121/) | 2 | [576–577](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=576) | [425](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=433) |
| [122](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/122/) | 3 | [578–579](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=578) | [425–426](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=433) |
| [123](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/123/) | 2 | [580–581](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=580) | [426](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=434) |
| [124](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/124/) | 6 | [582–585](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=582) | [426–427](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=434) |
| [125](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/) | 7 | [585–590](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=585) | [427–428](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=435) |
| [126](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/) | 23 | [591–609](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=591) | [428–432](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=436), [455](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=463) |
| [127](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/127/) | 14 | [610–619](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=610) | [433–435](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=441) |
| [128](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/128/) | 16 | [620–630](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=620) | [435–437](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=443) |
| [129](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/129/) | 20 | [631–635](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=631) | [437–438](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=445) |
| [130](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/130/) | 20 | [635–639](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=635) | [438–439](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=446) |
| [131](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/131/) | 20 | [640–644](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=640) | [439–440](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=447) |
| [132](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/132/) | 16 | [644–647](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=644) | [440–441](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=448) |
| [133](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/133/) | 6 | [648–652](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=648) | [441](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=449) |
| [134](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/134/) | 6 | [652–654](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=652) | [441–442](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=449) |
| [135](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/135/) | 13 | [655–664](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=655) | [442–444](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=450) |
| [136](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/136/) | 16 | [665–676](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=665) | [455–457](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=463) |
| [137](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/) | 14 | [677–687](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=677) | [444–446](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=452) |
| [138](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/138/) | 3 | [687–689](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=687) | [446](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=454) |
| [139](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/139/) | 5 | [689–692](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=689) | [447](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=455) |
| [140](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/140/) | 5 | [693–696](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=693) | [447–448](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=455) |
| [141](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/141/) | 5 | [697–700](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=697) | [448–449](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=456) |
| [142](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/142/) | 6 | [701–704](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=701) | [449–450](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=457) |
| [143](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/143/) | 9 | [705–713](https://archive.org/download/in.ernet.dli.2015.345581/2015.345581.Atharved-Bhashyam.pdf#page=705) | [450–451](https://wiswo.org/books/_resources/book-reference-pdfs/Griffith-1917-Hymns-of-the-Atharva-Veda-2.pdf#page=458) |

## Numbering

The URL ends in the mantra’s one-based reading position within its sukta. The JSON field `number` holds that position and `printed_number` holds the terminal number in the transcription. For example, the [second consecutive reading labelled 22 in 20.96](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/23/) has `number: 23` and `printed_number: 22`.

A `null` printed number marks an unnumbered stanza. This applies to 6.56.1, 15.16.2 and the 313 stanzas of kanda 11. The kanda 11 stanza counts also follow the [separately numbered chapter, revision 125018](https://sa.wikisource.org/w/index.php?oldid=125018). Some kanda 11 headings include an alternate sukta number, recorded in `alternate_sukta`. Kanda 15 subdivisions appear in `source_section` when the source gives a colon-separated heading.

The import removes ancillary numbering and typesetting labels and moves terminal numbers into metadata. It retains the source wording, accents, punctuation before the number and line breaks within each mantra.

## Reproduce the data

Run `python3 scripts/import_atharvaveda.py` with Python 3.9 or later and an internet connection. The importer checks the pinned source revision and its SHA-256 digest. It writes one JSON file per kanda in [editions/shaunaka/kandas](editions/shaunaka/kandas). The website reads these files during its Pages build.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../atharvaveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
