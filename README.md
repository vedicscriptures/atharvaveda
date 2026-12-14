<a href="https://vedicscriptures.github.io/docs/atharvaveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/atharvaveda.webp" alt="Flowering herbs beside a water bowl"></a>

# Atharvaveda API

The [Atharvaveda API](https://vedicscriptures.github.io/atharvaveda/) serves the **Shaunaka Samhita** in accented Devanagari. This edition contains 20 kandas, 731 suktas and 5,933 mantra records.

[Reader & API reference](https://vedicscriptures.github.io/docs/atharvaveda/) · [JSON index](https://vedicscriptures.github.io/atharvaveda/) · [Playground](https://vedicscriptures.github.io/?resource=atharvaveda/shaunaka/1/2/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/atharvaveda-api-database)

**Read kanda 1, sukta 2, mantra 1**

```sh
curl -fsSL https://vedicscriptures.github.io/atharvaveda/shaunaka/1/2/1/
```

| GET endpoint                                                                                  | Response                                           |
| --------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| [/atharvaveda/](https://vedicscriptures.github.io/atharvaveda/)                               | Available editions                                 |
| [/atharvaveda/shaunaka/](https://vedicscriptures.github.io/atharvaveda/shaunaka/)             | Kanda index and counts                             |
| [/atharvaveda/shaunaka/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/)         | A complete kanda, including its suktas and mantras |
| [/atharvaveda/shaunaka/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/)     | A sukta with its mantras in order                  |
| [/atharvaveda/shaunaka/1/1/1/](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/1/) | An individual mantra and its reference             |

The [Kaggle dataset](https://www.kaggle.com/datasets/ptprashanttripathi/atharvaveda-api-database) distributes the same chapter JSON for offline use.

## Dataset layout

The Shaunaka edition lives under `data/shaunaka/`, with separate kanda and sukta metadata. Each mantra is stored at `data/shaunaka/<kanda>/<sukta>/<mantra>/index.json`.

The `reference` identifies Atharvaveda, the Shaunaka recension and the kanda, sukta and mantra numbers applicable to the record.

## Source and license

Every numbered mantra in this collection has an `iast` transliteration of its accented Sanskrit. All 5,933 mantras across the 20 kandas have `translations.hi` and `translations.en`. The tables below identify the editions and the passages translated by the project.

**Hindi.** Kshemkarandas Trivedi, _Atharvaveda Bhashyam_. The translation follows his _bhāṣārtha_, including word glosses in parentheses, alternative interpretations and abbreviated repetitions. Spacing, spelling and punctuation have been normalized.

**English, kandas 1–19.** William Dwight Whitney, _Atharva-Veda Saṃhitā_, edited by Charles Rockwell Lanman (1905), vols. I–II. The API includes brackets, expressions of uncertainty and abbreviated refrains from the numbered translation. At 1.2.3 the print reads “(? ṛbhú)”.

For Book XX the English is based on Ralph T. H. Griffith, _The Hymns of the Atharva-Veda_, volume II, pp. 321–451 and 455–457 in the 1917 edition. Griffith’s abbreviated repetitions, Latin passages and differences in verse division are documented in the [kanda 20 table](#translation-pages-for-kanda-20).

The Sanskrit text follows the accented _Śaunaka Saṃhitā_. [Dataset license](LICENSE) · [Transcription notice](NOTICE.md)

## Translation pages for kanda 1

Page numbers refer to the printed volumes.

| Sukta                                                              | Mantras | Trivedi, printed pages | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------ | ------: | ---------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/1/)   |       4 |                    1–6 |                           1–2 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/2/)   |       4 |                   6–11 |                             3 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/3/)   |       9 |                  12–18 |                             4 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/4/)   |       4 |                  19–22 |                             5 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/)   |       4 |                  23–26 |                           5–6 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/6/)   |       4 |                  27–30 |                             6 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/7/)   |       7 |                  31–37 |                           7–8 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/8/)   |       4 |                  38–42 |                           8–9 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/9/)   |       4 |                  43–47 |                          9–10 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/10/) |       4 |                  48–51 |                            10 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/11/) |       6 |                  53–59 |                         11–12 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/12/) |       4 |                  61–66 |                         13–14 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/13/) |       4 |                  67–71 |                         14–15 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/14/) |       4 |                  72–76 |                         15–16 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/15/) |       4 |                  77–80 |                         16–17 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/16/) |       4 |                  81–85 |                         17–18 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/17/) |       4 |                  86–89 |                            18 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/18/) |       4 |                  90–94 |                            19 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/19/) |       4 |                  95–99 |                            20 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/20/) |       4 |                100–103 |                            21 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/21/) |       4 |                104–108 |                            22 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/22/) |       4 |                109–112 |                            23 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/23/) |       4 |                114–117 |                            24 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/24/) |       4 |                119–122 |                         24–25 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/25/) |       4 |                124–127 |                         25–26 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/26/) |       4 |                128–131 |                         26–27 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/27/) |       4 |                131–135 |                         27–28 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/28/) |       4 |                136–139 |                         28–29 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/29/) |       6 |                140–145 |                         29–30 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/30/) |       4 |                146–151 |                         30–31 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/31/) |       4 |                153–157 |                         31–32 |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/32/) |       4 |                157–161 |                         32–33 |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/33/) |       4 |                162–166 |                         33–34 |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/34/) |       5 |                167–172 |                         34–35 |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/35/) |       4 |                173–177 |                         35–36 |

## Translation pages for kanda 2

These 36 suktas contain 207 mantras. Page numbers refer to the printed volumes.

On printed p. 63 Whitney abbreviates 2.20–23, grouping verses 2–5 of each hymn. For these 20 English records, the API expands the repeated wording from the corresponding verse of 2.19 with the address printed for that hymn. In 2.23 the address is plural and the possessive becomes “yours”. Separately numbered abbreviations elsewhere follow the edition. In 2.3.6 the English parenthesis follows the scan. In 2.33.3 the Hindi ends at the close of the printed _bhāṣārtha_, before the commentary and grammatical notes.

| Sukta                                                              | Mantras | Trivedi, printed pages | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------ | ------: | ---------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/1/)   |       5 |                179–186 |                         37–39 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/2/)   |       5 |                188–195 |                         39–40 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/3/)   |       6 |                195–200 |                         40–41 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/4/)   |       6 |                201–206 |                         42–43 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/5/)   |       7 |                206–215 |                         43–45 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/6/)   |       5 |                216–221 |                         46–47 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/7/)   |       5 |                222–226 |                         47–48 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/8/)   |       5 |                227–231 |                         48–49 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/9/)   |       5 |                232–237 |                            50 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/10/) |       8 |                238–247 |                         51–52 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/11/) |       5 |                247–251 |                            53 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/12/) |       8 |                251–260 |                         54–55 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/13/) |       5 |                261–266 |                         56–57 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/14/) |       6 |                267–273 |                         58–59 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/15/) |       6 |                274–277 |                         59–60 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/16/) |       5 |                278–280 |                            60 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/17/) |       7 |                280–283 |                            61 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/18/) |       5 |                283–285 |                            62 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/19/) |       5 |                286–288 |                         62–63 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/20/) |       5 |                289–290 |                            63 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/21/) |       5 |                291–292 |                            63 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/22/) |       5 |                293–294 |                            63 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/23/) |       5 |                295–296 |                            63 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/24/) |       8 |                297–302 |                            64 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/25/) |       5 |                302–307 |                         64–66 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/26/) |       5 |                308–313 |                            66 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/27/) |       7 |                314–320 |                         67–68 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/28/) |       5 |                321–326 |                         68–69 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/29/) |       7 |                327–335 |                         70–71 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/30/) |       5 |                336–340 |                         72–73 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/31/) |       5 |                341–346 |                         73–74 |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/32/) |       6 |                347–351 |                         74–75 |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/33/) |       7 |                352–359 |                         76–77 |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/34/) |       5 |                360–365 |                         77–78 |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/35/) |       5 |                366–371 |                         79–80 |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/36/) |       8 |                372–381 |                         81–83 |

## Translation pages for kanda 3

These 31 suktas contain 230 mantras. Hindi pages count from the cover.

Trivedi translates 3.24.3–4 as a single sentence. Both Hindi records carry the joint gloss with its original double reference. The English records follow Whitney’s separate verses.

| Sukta                                                              | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------ | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/1/)   |       6 |                      6–12 |                         84–85 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/2/)   |       6 |                     13–18 |                         86–87 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/3/)   |       6 |                     19–26 |                         87–89 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/4/)   |       7 |                     27–35 |                         89–91 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/5/)   |       8 |                     35–43 |                         91–92 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/6/)   |       8 |                     44–51 |                         92–94 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/7/)   |       7 |                     51–58 |                         94–95 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/8/)   |       6 |                     59–65 |                         96–98 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/9/)   |       6 |                     66–71 |                         98–99 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/10/) |      13 |                     72–86 |                        99–103 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/11/) |       8 |                     87–95 |                       103–104 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/12/) |       9 |                    96–105 |                       104–107 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/13/) |       7 |                   106–112 |                       107–109 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/14/) |       6 |                   113–118 |                       109–111 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/15/) |       8 |                   119–127 |                       111–113 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/16/) |       7 |                   128–135 |                       113–114 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/17/) |       9 |                   136–144 |                       114–117 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/18/) |       6 |                   145–150 |                       117–119 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/19/) |       8 |                   151–158 |                       119–121 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/20/) |      10 |                   159–167 |                       121–123 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/21/) |      10 |                   168–177 |                       123–126 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/22/) |       6 |                   177–182 |                       126–127 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/23/) |       6 |                   183–188 |                       127–128 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/24/) |       7 |                   189–195 |                       129–130 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/25/) |       6 |                   196–201 |                       130–131 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/26/) |       6 |                   202–207 |                       131–132 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/27/) |       6 |                   208–214 |                       133–134 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/28/) |       6 |                   215–221 |                       134–135 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/29/) |       8 |                   222–230 |                       135–137 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/30/) |       7 |                   230–237 |                       137–139 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/31/) |      11 |                   237–245 |                       139–141 |

## Translation pages for kanda 4

These 40 suktas contain 324 mantras. Hindi pages count from the cover.

| Sukta                                                              | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------ | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/1/)   |       7 |                      6–15 |                       142–145 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/2/)   |       8 |                     16–25 |                       145–148 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/3/)   |       7 |                     26–31 |                       148–149 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/4/)   |       8 |                     32–38 |                       149–151 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/5/)   |       7 |                     39–45 |                       151–152 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/6/)   |       8 |                     46–53 |                       152–154 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/7/)   |       7 |                     53–59 |                       154–156 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/8/)   |       7 |                     60–65 |                       156–158 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/9/)   |      10 |                     66–75 |                       158–161 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/10/) |       7 |                     75–81 |                       161–163 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/11/) |      12 |                     82–94 |                       163–166 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/12/) |       7 |                     94–99 |                       166–168 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/) |       7 |                    99–104 |                       168–169 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/14/) |       9 |                   105–113 |                       169–172 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/15/) |      16 |                   114–127 |                       172–176 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/16/) |       9 |                   128–135 |                       176–178 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/17/) |       8 |                   136–141 |                       179–180 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/18/) |       8 |                   142–147 |                       181–182 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/19/) |       8 |                   148–153 |                       182–184 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/20/) |       9 |                   154–160 |                       184–186 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/21/) |       7 |                   161–168 |                       186–188 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/22/) |       7 |                   169–174 |                       188–189 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/23/) |       7 |                   175–181 |                       190–191 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/24/) |       7 |                   181–188 |                       191–193 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/25/) |       7 |                   188–194 |                       193–194 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/26/) |       7 |                   195–200 |                       194–195 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/27/) |       7 |                   201–206 |                       196–197 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/28/) |       7 |                   207–212 |                       197–198 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/29/) |       7 |                   213–219 |                       198–199 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/30/) |       8 |                   220–227 |                       200–201 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/) |       7 |                   228–233 |                       201–203 |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/32/) |       7 |                   234–240 |                       203–204 |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/33/) |       8 |                   241–245 |                           205 |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/34/) |       8 |                   246–254 |                       206–208 |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/35/) |       7 |                   255–261 |                       208–209 |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/36/) |      10 |                   261–268 |                       209–211 |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/37/) |      12 |                   268–277 |                       211–213 |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/38/) |       7 |                   278–284 |                       214–216 |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/39/) |      10 |                   285–291 |                       216–217 |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/40/) |       8 |                   292–296 |                       218–219 |

## Translation pages for kanda 5

These 31 suktas contain 376 mantras. Hindi pages count from the cover.

For 5.27 the API follows the twelve main verse numbers. Whitney also prints an alternate division in brackets.

| Sukta                                                              | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------ | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/1/)   |       9 |                      6–16 |                       220–222 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/2/)   |       9 |                     17–25 |                       223–224 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/3/)   |      11 |                     26–35 |                       224–227 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/4/)   |      10 |                     35–41 |                       227–228 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/5/)   |       9 |                     42–49 |                       228–230 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/6/)   |      14 |                     49–59 |                       230–232 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/7/)   |      10 |                     60–66 |                       232–233 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/8/)   |       9 |                     66–73 |                       233–235 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/9/)   |       8 |                     73–76 |                           235 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/10/) |       8 |                     77–79 |                           236 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/11/) |      11 |                     80–89 |                       236–239 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/) |      11 |                    90–100 |                       239–241 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/13/) |      11 |                   101–109 |                       242–244 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/14/) |      13 |                   109–117 |                       244–246 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/15/) |      11 |                   118–120 |                       246–247 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/16/) |      11 |                   121–123 |                           247 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/17/) |      18 |                   124–137 |                       247–250 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/18/) |      15 |                   137–147 |                       250–252 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/19/) |      15 |                   148–158 |                       252–254 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/20/) |      12 |                   159–168 |                       254–257 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/21/) |      12 |                   169–176 |                       257–258 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/22/) |      14 |                   177–186 |                       259–261 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/23/) |      13 |                   187–195 |                       261–263 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/24/) |      17 |                   196–202 |                       263–265 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/25/) |      13 |                   203–210 |                       265–267 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/26/) |      12 |                   210–216 |                       267–269 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/27/) |      12 |                   217–224 |                       269–271 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/28/) |      14 |                   224–236 |                       272–274 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/29/) |      15 |                   236–246 |                       274–276 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/30/) |      17 |                   246–257 |                       276–278 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/31/) |      12 |                   258–264 |                       278–280 |

## Translation pages for kanda 6

These 142 suktas contain 454 mantras. Hindi pages count from the cover.

| Sukta                                                                | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| -------------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/1/)     |       3 |                      8–10 |                       281–282 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/2/)     |       3 |                     10–12 |                           283 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/3/)     |       3 |                     12–15 |                       283–284 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/4/)     |       3 |                     16–17 |                       284–285 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/5/)     |       3 |                     18–19 |                           285 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/6/)     |       3 |                     20–22 |                           286 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/7/)     |       3 |                     22–23 |                       286–287 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/8/)     |       3 |                     24–26 |                           287 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/9/)     |       3 |                     26–28 |                       287–288 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/10/)   |       3 |                     28–29 |                           288 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/11/)   |       3 |                     30–32 |                       288–289 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/12/)   |       3 |                     32–34 |                       289–290 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/13/)   |       3 |                     34–36 |                           290 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/14/)   |       3 |                     36–38 |                       290–291 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/15/)   |       3 |                     38–40 |                           291 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/16/)   |       4 |                     40–43 |                       292–293 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/17/)   |       4 |                     43–45 |                           293 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/18/)   |       3 |                     45–47 |                       293–294 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/19/)   |       3 |                     47–48 |                           294 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/20/)   |       3 |                     49–51 |                           295 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/21/)   |       3 |                     51–53 |                       295–296 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/22/)   |       3 |                     54–56 |                       296–297 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/23/)   |       3 |                     57–58 |                       297–298 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/24/)   |       3 |                     59–61 |                           298 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/25/)   |       3 |                     61–62 |                       298–299 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/26/)   |       3 |                     63–64 |                           299 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/27/)   |       3 |                     65–68 |                       299–300 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/28/)   |       3 |                     68–70 |                       300–301 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/29/)   |       3 |                     71–73 |                           301 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/30/)   |       3 |                     74–76 |                           302 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/31/)   |       3 |                     76–79 |                       303–304 |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/32/)   |       3 |                     81–83 |                           304 |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/33/)   |       3 |                     83–85 |                           305 |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/)   |       5 |                     85–87 |                           306 |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/35/)   |       3 |                     88–90 |                       306–307 |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/36/)   |       3 |                     90–91 |                       307–308 |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/37/)   |       3 |                     92–93 |                           308 |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/38/)   |       4 |                     94–96 |                           309 |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/39/)   |       3 |                     97–98 |                       309–310 |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/40/)   |       3 |                    99–101 |                           310 |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/41/)   |       3 |                   101–103 |                           311 |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/42/)   |       3 |                   104–105 |                       311–312 |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/43/)   |       3 |                   105–107 |                           312 |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/44/)   |       3 |                   107–109 |                       312–313 |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/45/)   |       3 |                   110–112 |                       313–314 |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/46/)   |       3 |                   112–114 |                       314–315 |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/47/)   |       3 |                   115–117 |                           315 |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/48/)   |       3 |                   118–119 |                           316 |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/49/)   |       3 |                   119–122 |                       316–317 |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/50/)   |       3 |                   123–125 |                       317–318 |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/51/)   |       3 |                   125–127 |                       318–319 |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/52/)   |       3 |                   128–130 |                       319–320 |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/53/)   |       3 |                   130–132 |                       320–321 |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/54/)   |       3 |                   133–134 |                       321–322 |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/55/)   |       3 |                   135–137 |                           322 |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/56/)   |       3 |                   138–140 |                           323 |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/57/)   |       3 |                   140–142 |                       323–324 |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/58/)   |       3 |                   143–144 |                           324 |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/59/)   |       3 |                   145–146 |                           325 |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/60/)   |       3 |                   147–149 |                       325–326 |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/61/)   |       3 |                   149–151 |                       326–327 |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/62/)   |       3 |                   152–154 |                       327–328 |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/63/)   |       4 |                   155–158 |                       328–329 |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/64/)   |       3 |                   158–160 |                       329–330 |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/65/)   |       3 |                   161–162 |                           330 |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/66/)   |       3 |                   163–165 |                       330–331 |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/67/)   |       3 |                   165–167 |                           331 |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/68/)   |       3 |                   167–169 |                           332 |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/69/)   |       3 |                   170–172 |                       332–333 |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/70/)   |       3 |                   172–174 |                       333–334 |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/71/)   |       3 |                   175–176 |                       334–335 |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/72/)   |       3 |                   177–179 |                           335 |
| [73](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/73/)   |       3 |                   180–182 |                       335–336 |
| [74](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/74/)   |       3 |                   183–185 |                       336–337 |
| [75](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/75/)   |       3 |                   185–188 |                       337–338 |
| [76](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/76/)   |       4 |                   188–191 |                           338 |
| [77](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/77/)   |       3 |                   191–193 |                       338–339 |
| [78](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/78/)   |       3 |                   193–195 |                       339–340 |
| [79](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/79/)   |       3 |                   195–197 |                           340 |
| [80](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/80/)   |       3 |                   197–199 |                       340–341 |
| [81](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/81/)   |       3 |                   200–201 |                       341–342 |
| [82](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/82/)   |       3 |                   202–204 |                           342 |
| [83](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/83/)   |       4 |                   204–207 |                       342–343 |
| [84](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/84/)   |       4 |                   208–211 |                       343–344 |
| [85](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/85/)   |       3 |                   211–213 |                           344 |
| [86](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/86/)   |       3 |                   213–215 |                           345 |
| [87](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/87/)   |       3 |                   215–217 |                       345–346 |
| [88](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/88/)   |       3 |                   218–220 |                           346 |
| [89](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/89/)   |       3 |                   220–222 |                           347 |
| [90](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/90/)   |       3 |                   222–224 |                           347 |
| [91](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/91/)   |       3 |                   225–227 |                           348 |
| [92](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/92/)   |       3 |                   227–230 |                       348–349 |
| [93](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/93/)   |       3 |                   230–233 |                           349 |
| [94](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/94/)   |       3 |                   233–235 |                           350 |
| [95](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/95/)   |       3 |                   235–237 |                       350–351 |
| [96](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/96/)   |       3 |                   237–239 |                           351 |
| [97](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/97/)   |       3 |                   240–242 |                       351–352 |
| [98](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/98/)   |       3 |                   243–245 |                       352–353 |
| [99](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/99/)   |       3 |                   246–247 |                           353 |
| [100](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/100/) |       3 |                   248–249 |                           354 |
| [101](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/101/) |       3 |                   250–251 |                       354–355 |
| [102](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/102/) |       3 |                   252–254 |                           355 |
| [103](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/103/) |       3 |                   254–256 |                           356 |
| [104](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/104/) |       3 |                   256–258 |                           356 |
| [105](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/105/) |       3 |                   259–260 |                           357 |
| [106](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/106/) |       3 |                   260–262 |                       357–358 |
| [107](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/107/) |       4 |                   263–264 |                           358 |
| [108](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/108/) |       5 |                   265–268 |                       358–359 |
| [109](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/109/) |       3 |                   269–270 |                       359–360 |
| [110](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/110/) |       3 |                   271–273 |                       360–361 |
| [111](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/111/) |       4 |                   273–275 |                           361 |
| [112](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/112/) |       3 |                   276–278 |                           362 |
| [113](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/113/) |       3 |                   279–281 |                       362–363 |
| [114](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/114/) |       3 |                   281–283 |                       363–364 |
| [115](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/115/) |       3 |                   284–285 |                       364–365 |
| [116](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/116/) |       3 |                   286–288 |                       365–366 |
| [117](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/117/) |       3 |                   288–291 |                       366–367 |
| [118](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/118/) |       3 |                   291–293 |                       367–368 |
| [119](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/119/) |       3 |                   294–296 |                       368–369 |
| [120](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/120/) |       3 |                   296–299 |                       369–370 |
| [121](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/121/) |       4 |                   299–302 |                       370–371 |
| [122](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/122/) |       5 |                   302–307 |                       371–372 |
| [123](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/123/) |       5 |                   307–310 |                       372–373 |
| [124](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/124/) |       3 |                   311–313 |                       373–374 |
| [125](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/125/) |       3 |                   314–316 |                       374–375 |
| [126](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/126/) |       3 |                   317–319 |                       375–376 |
| [127](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/127/) |       3 |                   319–321 |                           376 |
| [128](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/128/) |       4 |                   321–323 |                       377–378 |
| [129](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/129/) |       3 |                   324–325 |                           378 |
| [130](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/130/) |       4 |                   326–328 |                           379 |
| [131](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/131/) |       3 |                   329–330 |                       379–380 |
| [132](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/132/) |       5 |                   331–333 |                           380 |
| [133](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/133/) |       5 |                   333–337 |                       380–381 |
| [134](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/134/) |       3 |                   337–339 |                       381–382 |
| [135](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/135/) |       3 |                   339–341 |                           382 |
| [136](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/136/) |       3 |                   341–342 |                           383 |
| [137](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/137/) |       3 |                   343–344 |                           383 |
| [138](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/138/) |       5 |                   345–348 |                           384 |
| [139](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/139/) |       5 |                   349–352 |                       384–385 |
| [140](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/140/) |       3 |                   352–354 |                       385–386 |
| [141](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/141/) |       3 |                   355–356 |                       386–387 |
| [142](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/142/) |       3 |                   357–358 |                           387 |

## Translation pages for kanda 7

These 118 suktas contain 286 mantras. Hindi pages count from the cover.

The English of 7.109 follows Whitney, pp. 464–465. At 7.80.1 both translators include the opening words about the full moon that are absent from the dataset’s Sanskrit transcription. English verse references in parentheses use the alternative numbering printed with the hymns.

| Sukta                                                                | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| -------------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/1/)     |       2 |                     10–12 |                       389–390 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/2/)     |       1 |                        13 |                           390 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/3/)     |       1 |                        14 |                           390 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/4/)     |       1 |                        15 |                           391 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/5/)     |       5 |                     16–20 |                       391–392 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/6/)     |       4 |                     21–24 |                       392–394 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/7/)     |       1 |                     25–26 |                           394 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/8/)     |       1 |                     26–27 |                           394 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/9/)     |       4 |                     27–30 |                           395 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/10/)   |       1 |                     30–31 |                       395–396 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/11/)   |       1 |                        32 |                           396 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/12/)   |       4 |                     33–35 |                       396–397 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/13/)   |       2 |                     35–36 |                           397 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/14/)   |       4 |                     37–40 |                       397–399 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/15/)   |       1 |                        41 |                           399 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/16/)   |       1 |                        42 |                           399 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/17/)   |       4 |                     43–45 |                       399–400 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/18/)   |       2 |                     46–47 |                       400–401 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/19/)   |       1 |                        48 |                           401 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/20/)   |       6 |                     49–53 |                       402–403 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/21/)   |       1 |                        54 |                           403 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/22/)   |       2 |                     55–56 |                       403–404 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/23/)   |       1 |                        57 |                           404 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/24/)   |       1 |                     57–58 |                           404 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/25/)   |       2 |                     58–60 |                       404–405 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/26/)   |       8 |                     60–66 |                       405–407 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/27/)   |       1 |                     67–68 |                           407 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/28/)   |       1 |                     68–69 |                       407–408 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/29/)   |       2 |                     69–71 |                       408–409 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/30/)   |       1 |                     71–72 |                           409 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/31/)   |       1 |                     72–73 |                           409 |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/32/)   |       1 |                     73–74 |                       409–410 |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/33/)   |       1 |                        74 |                           410 |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/34/)   |       1 |                        75 |                           410 |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/35/)   |       3 |                     76–78 |                           411 |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/36/)   |       1 |                        79 |                       411–412 |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/37/)   |       1 |                        79 |                           412 |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/38/)   |       5 |                     80–83 |                       412–413 |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/39/)   |       1 |                        84 |                           414 |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/40/)   |       2 |                     85–86 |                           414 |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/41/)   |       2 |                     87–88 |                           415 |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/42/)   |       2 |                     89–90 |                           415 |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/43/)   |       1 |                        91 |                           416 |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/44/)   |       1 |                        92 |                           416 |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/45/)   |       2 |                     93–94 |                       416–417 |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/46/)   |       3 |                     94–96 |                       417–418 |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/47/)   |       2 |                     97–98 |                           418 |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/48/)   |       2 |                    99–100 |                       418–419 |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/49/)   |       2 |                   101–103 |                           419 |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/50/)   |       9 |                   103–109 |                       419–421 |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/51/)   |       1 |                       110 |                       421–422 |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/52/)   |       2 |                   111–112 |                           422 |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/53/)   |       7 |                   113–117 |                       423–424 |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/54/)   |       2 |                   118–119 |                       424–425 |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/55/)   |       1 |                       120 |                           425 |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/56/)   |       8 |                   121–125 |                       425–427 |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/57/)   |       2 |                   126–128 |                           427 |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/58/)   |       2 |                   128–129 |                       427–428 |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/59/)   |       1 |                       130 |                           428 |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/60/)   |       7 |                   131–135 |                       428–430 |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/61/)   |       2 |                   135–136 |                           430 |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/62/)   |       1 |                       137 |                       430–431 |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/63/)   |       1 |                       138 |                           431 |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/64/)   |       2 |                   139–140 |                       431–432 |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/65/)   |       3 |                   140–142 |                           432 |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/66/)   |       1 |                   142–143 |                       432–433 |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/67/)   |       1 |                       143 |                           433 |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/68/)   |       3 |                   144–146 |                       433–434 |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/69/)   |       1 |                   146–147 |                           434 |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/70/)   |       5 |                   147–150 |                       434–435 |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/71/)   |       1 |                       151 |                       435–436 |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/72/)   |       3 |                   151–154 |                           436 |
| [73](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/73/)   |      11 |                   155–164 |                       436–439 |
| [74](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/74/)   |       4 |                   165–167 |                       439–440 |
| [75](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/75/)   |       2 |                   168–169 |                       440–441 |
| [76](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/76/)   |       6 |                   170–173 |                       441–443 |
| [77](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/77/)   |       3 |                   174–176 |                           443 |
| [78](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/78/)   |       2 |                   176–177 |                           444 |
| [79](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/79/)   |       4 |                   178–181 |                       444–445 |
| [80](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/80/)   |       4 |                   182–185 |                       445–446 |
| [81](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/81/)   |       6 |                   185–190 |                       446–448 |
| [82](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/82/)   |       6 |                   191–195 |                       448–449 |
| [83](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/83/)   |       4 |                   196–199 |                       449–451 |
| [84](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/84/)   |       3 |                   199–201 |                           451 |
| [85](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/85/)   |       1 |                   202–203 |                           452 |
| [86](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/86/)   |       1 |                   203–204 |                           452 |
| [87](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/87/)   |       1 |                   204–205 |                       452–453 |
| [88](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/88/)   |       1 |                       205 |                           453 |
| [89](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/89/)   |       4 |                   206–208 |                       453–454 |
| [90](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/90/)   |       3 |                   209–211 |                       454–455 |
| [91](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/91/)   |       1 |                       212 |                           455 |
| [92](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/92/)   |       1 |                       213 |                           456 |
| [93](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/93/)   |       1 |                       214 |                           456 |
| [94](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/94/)   |       1 |                       214 |                           456 |
| [95](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/95/)   |       3 |                   215–217 |                           457 |
| [96](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/96/)   |       1 |                       217 |                       457–458 |
| [97](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/97/)   |       8 |                   218–224 |                       458–460 |
| [98](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/98/)   |       1 |                   224–225 |                           460 |
| [99](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/99/)   |       1 |                   225–226 |                       460–461 |
| [100](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/100/) |       1 |                       226 |                           461 |
| [101](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/101/) |       1 |                       227 |                           461 |
| [102](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/102/) |       1 |                       228 |                       461–462 |
| [103](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/103/) |       1 |                       229 |                           462 |
| [104](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/104/) |       1 |                       230 |                           462 |
| [105](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/105/) |       1 |                   230–231 |                       462–463 |
| [106](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/106/) |       1 |                   231–232 |                           463 |
| [107](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/107/) |       1 |                       232 |                           463 |
| [108](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/108/) |       2 |                   233–234 |                       463–464 |
| [109](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/109/) |       7 |                   235–240 |                       464–465 |
| [110](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/110/) |       3 |                   241–242 |                           466 |
| [111](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/111/) |       1 |                       243 |                           467 |
| [112](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/112/) |       2 |                       244 |                           467 |
| [113](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/113/) |       2 |                   245–246 |                       467–468 |
| [114](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/114/) |       2 |                   246–247 |                           468 |
| [115](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/115/) |       4 |                   248–250 |                       468–469 |
| [116](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/116/) |       2 |                   251–252 |                       469–470 |
| [117](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/117/) |       1 |                   252–253 |                           470 |
| [118](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/118/) |       1 |                       254 |                           470 |

## Translation pages for kanda 8

These 10 suktas contain 259 mantras. Hindi pages count from the cover.

Trivedi prints a joint Hindi gloss for each of the pairs 8.6.1–2, 8.7.18–19, 8.10.14–15 and 8.10.16–17. Each pair retains its joint gloss. Sukta 8.10 maps 67 numbered Hindi units in six _paryāyas_ to 33 API mantras by their Sanskrit wording. The source numbers are kept inside the glosses. The Hindi of 8.4.7–9 follows Trivedi, vol. II, pp. 1840–1841.

| Sukta                                                              | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------ | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/1/)   |      21 |                      6–22 |                       472–475 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/2/)   |      28 |                     23–45 |                       475–481 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/)   |      26 |                     46–66 |                       481–486 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/4/)   |      25 |                     67–86 |                       486–490 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/5/)   |      22 |                    87–102 |                       490–493 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/6/)   |      26 |                   103–123 |                       493–498 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/7/)   |      28 |                   124–142 |                       498–502 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/8/)   |      24 |                   143–159 |                       502–507 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/9/)   |      26 |                   160–184 |                       507–511 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/10/) |      33 |                   185–215 |                       511–516 |

## Translation pages for kanda 9

These 10 suktas contain 302 mantras. Hindi pages count from the cover.

Sukta 9.6 maps 73 Hindi units in six _paryāyas_ to 62 API mantras. Trivedi’s joint glosses are retained at 9.6.16–17, 21–22, 51–52 and 60–61, and at 9.7.20–21. The translations at 9.6.56–59 follow the readings of their respective editions.

| Sukta                                                              | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------ | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/1/)   |      24 |                      7–24 |                       517–521 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/2/)   |      25 |                     25–42 |                       521–525 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/3/)   |      31 |                     43–62 |                       525–529 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/4/)   |      24 |                     63–81 |                       529–532 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/5/)   |      38 |                    82–113 |                       533–538 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/6/)   |      62 |                   114–147 |                       539–546 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/7/)   |      26 |                   148–159 |                       547–549 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/8/)   |      22 |                   160–169 |                       549–552 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/9/)   |      22 |                   170–195 |                       552–556 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/9/10/) |      28 |                   196–224 |                       556–561 |

## Translation pages for kanda 10

These 10 suktas contain 350 mantras. Hindi pages count from the cover.

For 10.1.18–19 the digital Hindi transcription presents two consecutively numbered translations together. The API separates them at Trivedi’s printed end of verse 18.

| Sukta                                                               | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/1/)   |      32 |                      6–27 |                       562–567 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/2/)   |      33 |                     28–51 |                       567–572 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/3/)   |      25 |                     52–66 |                       572–575 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/4/)   |      26 |                     67–84 |                       575–579 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/5/)   |      50 |                    84–111 |                       579–585 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/6/)   |      35 |                   112–133 |                       585–589 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/7/)   |      44 |                   134–165 |                       589–595 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/8/)   |      44 |                   166–199 |                       595–601 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/9/)   |      27 |                   200–216 |                       602–605 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/10/10/) |      34 |                   217–239 |                       605–609 |

## Translation pages for kanda 11

These 10 suktas contain 313 mantras. Hindi pages count from the cover.

Trivedi gives a joint gloss for 11.3.23–24. Both records retain it. His reading at 11.3.23 and Whitney’s differ from the API’s Sanskrit incipit. The Hindi of 11.2.18 is transcribed from the word gloss on printed p. 2486.

| Sukta                                                               | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/1/)   |      37 |                      4–37 |                       612–619 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/2/)   |      31 |                     38–61 |                       620–625 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/3/)   |      56 |                    62–103 |                       625–632 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/4/)   |      26 |                   104–121 |                       632–635 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/5/)   |      26 |                   122–143 |                       636–640 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/6/)   |      23 |                   144–158 |                       640–643 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/7/)   |      27 |                   158–177 |                       643–647 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/8/)   |      34 |                   178–203 |                       647–651 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/9/)   |      26 |                   204–224 |                       651–655 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/11/10/) |      27 |                   224–243 |                       655–659 |

## Translation pages for kanda 12

These 5 suktas contain 304 mantras. Hindi pages count from the cover.

At 12.5.1 the Hindi ends with the translation before the Sanskrit grammatical notes. Whitney’s notes following 12.4.53 are excluded.

| Sukta                                                             | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ----------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/1/) |      63 |                      5–56 |                       660–672 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/2/) |      55 |                     57–99 |                       672–682 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/3/) |      60 |                   100–151 |                       682–693 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/4/) |      53 |                   152–189 |                       693–701 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/12/5/) |      73 |                   190–221 |                       701–707 |

## Translation pages for kanda 13

These 4 suktas contain 188 mantras. Hindi pages count from the cover.

In 13.4, Trivedi gives joint glosses for verses 41–42, 48–49 and 55–56. Both records in each pair carry the shared gloss. For verse 49 the joint translation was taken from the printed text of verses 48–49. At 13.4.15 the translation ends before the separate commentary on verses 14–15.

| Sukta                                                             | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ----------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/1/) |      60 |                      5–51 |                       709–719 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/2/) |      46 |                     52–89 |                       719–727 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/3/) |      26 |                    90–111 |                       727–731 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/13/4/) |      56 |                   112–134 |                       732–737 |

## Translation pages for kanda 14

These 2 suktas contain 139 mantras. Hindi pages count from the cover.

Trivedi gives two interpretations at 14.2.3 and 14.2.4. Both are retained.

| Sukta                                                             | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ----------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/) |      64 |                      4–55 |                       740–753 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/2/) |      75 |                    56–113 |                       753–768 |

## Translation pages for kanda 15

These 18 suktas contain 220 mantras. Hindi pages count from the cover.

The API’s numbered passages follow the shorter Sanskrit divisions. Whitney’s internal numbers identify the passages within his longer paragraphs in sections 2, 4–6 and 13–14. In 15.2 and 15.5, clauses crossing a printed division have been moved to the corresponding Sanskrit passage. The bracketed Hindi refrain at 15.2.4, 12, 18 and 24 supplies the API’s repeated “who knows thus” from the parallel passage. Trivedi’s Hindi gloss for 15.5.5 follows his kanda 15 volume, page 38 counting from the cover. At 15.13.14 and 15.14.9 the English opening words follow printed p. 788.

| Sukta                                                               | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/1/)   |       8 |                       4–8 |                           773 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/2/)   |      28 |                      9–24 |                       773–776 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/3/)   |      11 |                     25–29 |                       776–777 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/4/)   |      18 |                     30–36 |                       777–778 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/5/)   |      16 |                     37–42 |                       778–780 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/6/)   |      26 |                     43–53 |                       780–781 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/7/)   |       5 |                     53–56 |                       781–782 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/8/)   |       3 |                     57–58 |                           782 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/9/)   |       3 |                     58–59 |                           783 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/10/) |      11 |                     60–64 |                       783–784 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/11/) |      11 |                     65–67 |                       784–785 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/12/) |      11 |                     68–71 |                       785–786 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/13/) |      14 |                     72–76 |                       786–788 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/14/) |      24 |                     77–86 |                       788–789 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/15/) |       9 |                     86–90 |                       789–790 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/16/) |       7 |                     91–93 |                           790 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/17/) |      10 |                     94–98 |                           791 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/15/18/) |       5 |                    99–101 |                           791 |

## Translation pages for kanda 16

These 9 suktas contain 103 mantras. Hindi pages count from the cover.

Whitney’s internal verse numbers are used in sections 5 and 8. At 16.8.32 the API repeats the Sanskrit of 16.8.3, _sa grāhyāḥ pāśān mā moci_, with different accentuation. Both translations therefore follow the wording of 16.8.3. Trivedi and Whitney print a different reading at 16.8.32, referring to the fetter of death. At 16.6.9 Trivedi explicitly supplies the verb from 16.6.7.

| Sukta                                                             | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ----------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/1/) |      13 |                       4–9 |                       794–795 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/2/) |       6 |                     10–12 |                       795–796 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/3/) |       6 |                     12–15 |                       796–797 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/4/) |       7 |                     16–19 |                           797 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/5/) |      10 |                     20–23 |                           798 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/6/) |      11 |                     23–28 |                       798–800 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/7/) |      13 |                     29–34 |                       800–801 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/8/) |      33 |                     35–44 |                       801–803 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/16/9/) |       4 |                     44–46 |                       803–804 |

## Translation pages for kanda 17

This sukta contains 30 mantras. Hindi pages count from the cover.

| Sukta                                                             | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ----------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/17/1/) |      30 |                   424–448 |                       806–812 |

## Translation pages for kanda 18

These 4 suktas contain 283 mantras. Hindi pages count from the cover.

| Sukta                                                             | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ----------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/) |      61 |                   464–516 |                       815–830 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/2/) |      60 |                   517–565 |                       830–846 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/3/) |      73 |                   566–627 |                       846–869 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/4/) |      89 |                   628–691 |                       869–894 |

## Translation pages for kanda 19

These 72 suktas contain 453 mantras. Hindi pages count from the cover.

The Hindi for 19.36.1–2 is aligned by its Sanskrit opening. Whitney’s divisions at 19.38, 47, 49, 54, 55 and 57 are reconciled with the API by matching the text across verse boundaries.

| Sukta                                                               | Mantras | Trivedi, pages from cover | Whitney–Lanman, printed pages |
| ------------------------------------------------------------------- | ------: | ------------------------: | ----------------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/1/)   |       3 |                     10–12 |                       898–899 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/2/)   |       5 |                     13–16 |                       899–900 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/3/)   |       4 |                     17–19 |                       900–901 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/4/)   |       4 |                     20–23 |                       901–902 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/5/)   |       1 |                        24 |                           902 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/6/)   |      16 |                     25–39 |                       902–906 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/7/)   |       5 |                     40–46 |                       906–909 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/8/)   |       7 |                     47–53 |                       909–911 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/9/)   |      14 |                     53–65 |                       912–915 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/10/) |      10 |                     66–74 |                       915–916 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/11/) |       6 |                     75–80 |                       917–918 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/12/) |       1 |                     80–81 |                           918 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/13/) |      11 |                     81–90 |                       918–921 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/14/) |       1 |                        91 |                           921 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/15/) |       6 |                     92–96 |                       921–923 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/16/) |       2 |                     97–98 |                       923–924 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/17/) |      10 |                    99–105 |                       924–925 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/18/) |      10 |                   106–111 |                       925–926 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/19/) |      11 |                   111–117 |                       926–927 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/20/) |       4 |                   117–120 |                       927–928 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/21/) |       1 |                   120–121 |                       928–929 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/22/) |      21 |                   122–127 |                       929–931 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/23/) |      30 |                   127–136 |                       931–934 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/24/) |       8 |                   136–142 |                       934–936 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/25/) |       1 |                   142–143 |                           936 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/26/) |       4 |                   143–146 |                       936–937 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/27/) |      15 |                   147–157 |                       937–941 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/28/) |      10 |                   157–164 |                       941–942 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/29/) |       9 |                   164–167 |                       942–943 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/30/) |       5 |                   167–170 |                       943–944 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/31/) |      14 |                   171–181 |                       944–947 |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/32/) |      10 |                   181–188 |                       947–949 |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/33/) |       5 |                   188–192 |                       949–950 |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/34/) |      10 |                   193–199 |                       950–953 |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/35/) |       5 |                   200–203 |                       953–954 |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/36/) |       6 |                   204–207 |                       955–956 |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/37/) |       4 |                   208–210 |                       956–957 |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/38/) |       3 |                   211–212 |                       957–958 |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/39/) |      10 |                   212–220 |                       958–961 |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/40/) |       4 |                   220–223 |                       961–963 |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/41/) |       1 |                   223–224 |                           963 |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/42/) |       4 |                   224–227 |                       963–965 |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/43/) |       8 |                   227–232 |                       965–966 |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/44/) |      10 |                   232–239 |                       966–968 |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/45/) |      10 |                   239–245 |                       969–972 |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/46/) |       7 |                   246–251 |                       972–974 |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/47/) |       9 |                   252–258 |                       974–977 |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/48/) |       6 |                   258–262 |                       977–978 |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/49/) |      10 |                   262–272 |                       978–983 |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/50/) |       7 |                   273–276 |                       983–985 |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/51/) |       2 |                   277–278 |                           985 |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/52/) |       5 |                   279–282 |                       985–987 |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/53/) |      10 |                   282–289 |                       987–989 |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/54/) |       5 |                   290–293 |                       989–991 |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/55/) |       6 |                   293–298 |                       991–993 |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/56/) |       6 |                   298–303 |                       993–996 |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/57/) |       5 |                   303–307 |                       996–998 |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/58/) |       6 |                   308–312 |                      998–1000 |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/59/) |       3 |                   313–314 |                     1000–1001 |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/60/) |       2 |                   315–316 |                     1001–1002 |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/61/) |       1 |                   316–317 |                          1002 |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/62/) |       1 |                       317 |                          1003 |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/63/) |       1 |                   318–319 |                          1003 |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/64/) |       4 |                   319–321 |                     1003–1004 |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/65/) |       1 |                   322–323 |                          1005 |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/66/) |       1 |                   323–324 |                          1005 |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/67/) |       8 |                   324–325 |                     1005–1006 |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/68/) |       1 |                       326 |                     1006–1007 |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/69/) |       4 |                   326–327 |                     1007–1008 |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/70/) |       1 |                       328 |                          1008 |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/71/) |       1 |                   328–329 |                          1008 |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/72/) |       1 |                       329 |                          1009 |

## Translation pages for kanda 20

These 143 suktas contain 959 mantras. Hindi pages count from the cover.

Griffith sometimes refers readers to an earlier hymn. The API supplies the repeated translation at its new location. In 20.3.2 the final clause is translated from Sanskrit, as is 20.6.9. At 20.96.19–20 and 23–24 the English follows the parallel at 2.33.3–4 and 6–7 in Whitney. Trivedi omits the Sanskrit at 20.96.22. Both languages there are project translations and retain the uncertain anatomical term _vanaṃkaraṇa_. His Hindi numbered 22–24 belongs to API 20.96.23–25. In 20.129–132 Griffith’s lines are divided at the corresponding Sanskrit boundaries. The English for 20.133–134 and 20.135.1–5 follows Trivedi’s Hindi interpretation. The English for 20.126.16–17 and 20.136 translates Griffith’s Latin in Appendix I, pp. 455–457.

| Sukta                                                                 | Mantras | Trivedi, pages from cover | Griffith, printed pages |
| --------------------------------------------------------------------- | ------: | ------------------------: | ----------------------: |
| [1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/1/)     |       3 |                     22–24 |                     321 |
| [2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/2/)     |       4 |                     24–26 |                 321–322 |
| [3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/3/)     |       3 |                     27–28 |                     322 |
| [4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/4/)     |       3 |                     29–30 |                     322 |
| [5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/5/)     |       7 |                     31–35 |                     323 |
| [6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/6/)     |       9 |                     35–40 |                     324 |
| [7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/)     |       4 |                     41–43 |                 324–325 |
| [8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/8/)     |       3 |                     44–46 |                     325 |
| [9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/9/)     |       4 |                     47–50 |                 325–326 |
| [10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/10/)   |       2 |                     50–51 |                     326 |
| [11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/11/)   |      11 |                     52–61 |                 326–328 |
| [12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/12/)   |       7 |                     62–68 |                 328–329 |
| [13](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/13/)   |       4 |                     69–72 |                 329–330 |
| [14](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/14/)   |       4 |                     73–76 |                     330 |
| [15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/15/)   |       6 |                     76–81 |                 330–331 |
| [16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/)   |      12 |                     82–93 |                 332–333 |
| [17](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/)   |      12 |                    93–103 |                 334–335 |
| [18](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/18/)   |       6 |                   104–107 |                 335–336 |
| [19](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/19/)   |       7 |                   108–111 |                     336 |
| [20](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/20/)   |       7 |                   112–115 |                     337 |
| [21](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/21/)   |      11 |                   116–126 |                 337–339 |
| [22](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/22/)   |       6 |                   127–130 |                     340 |
| [23](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/23/)   |       9 |                   131–136 |                 340–341 |
| [24](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/24/)   |       9 |                   137–142 |                 341–342 |
| [25](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/25/)   |       7 |                   142–149 |                 342–343 |
| [26](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/26/)   |       6 |                   149–153 |                 343–344 |
| [27](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/27/)   |       6 |                   154–157 |                 344–345 |
| [28](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/28/)   |       4 |                   157–159 |                     345 |
| [29](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/29/)   |       5 |                   160–163 |                 345–346 |
| [30](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/)   |       5 |                   163–168 |                 346–347 |
| [31](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/31/)   |       5 |                   168–173 |                 347–348 |
| [32](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/32/)   |       3 |                   173–175 |                     348 |
| [33](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/33/)   |       3 |                   176–178 |                     349 |
| [34](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/34/)   |      18 |                   179–195 |                 349–352 |
| [35](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/35/)   |      16 |                   196–212 |                 352–356 |
| [36](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/36/)   |      11 |                   213–222 |                 356–357 |
| [37](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/37/)   |      11 |                   223–232 |                 358–359 |
| [38](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/38/)   |       6 |                   233–236 |                     360 |
| [39](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/39/)   |       5 |                   237–239 |                 360–361 |
| [40](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/40/)   |       3 |                   239–241 |                     361 |
| [41](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/41/)   |       3 |                   241–243 |                     362 |
| [42](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/42/)   |       3 |                   244–245 |                     363 |
| [43](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/43/)   |       3 |                   246–247 |                     363 |
| [44](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/44/)   |       3 |                   248–249 |                     364 |
| [45](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/45/)   |       3 |                   250–251 |                     364 |
| [46](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/46/)   |       3 |                   252–253 |                 364–365 |
| [47](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/47/)   |      21 |                   254–263 |                 365–367 |
| [48](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/48/)   |       6 |                   264–268 |                     367 |
| [49](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/49/)   |       7 |                   268–274 |                     368 |
| [50](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/50/)   |       2 |                   275–276 |                     369 |
| [51](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/)   |       4 |                   277–279 |                     369 |
| [52](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/)   |       3 |                   280–282 |                     370 |
| [53](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/53/)   |       3 |                   283–284 |                     370 |
| [54](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/)   |       3 |                   285–287 |                 370–371 |
| [55](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/)   |       3 |                   288–290 |                     371 |
| [56](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/56/)   |       6 |                   290–295 |                 371–372 |
| [57](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/57/)   |      16 |                   295–303 |                 372–374 |
| [58](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/)   |       4 |                   304–307 |                     374 |
| [59](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/59/)   |       4 |                   307–310 |                     375 |
| [60](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/60/)   |       6 |                   310–313 |                     375 |
| [61](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/61/)   |       6 |                   314–317 |                 376–377 |
| [62](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/)   |      10 |                   318–323 |                     377 |
| [63](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/63/)   |       9 |                   324–329 |                 377–378 |
| [64](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/)   |       6 |                   330–333 |                 378–379 |
| [65](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/65/)   |       3 |                   334–335 |                     379 |
| [66](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/66/)   |       3 |                   336–338 |                 379–380 |
| [67](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/67/)   |       7 |                   339–346 |                 380–381 |
| [68](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/68/)   |      12 |                   347–353 |                 382–383 |
| [69](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/69/)   |      12 |                   354–360 |                     383 |
| [70](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/70/)   |      20 |                   361–372 |                 384–386 |
| [71](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/71/)   |      16 |                   373–382 |                 386–387 |
| [72](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/72/)   |       3 |                   383–387 |                 387–388 |
| [73](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/)   |       6 |                   388–392 |                 388–389 |
| [74](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/74/)   |       7 |                   393–396 |                 389–390 |
| [75](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/75/)   |       3 |                   397–400 |                 390–391 |
| [76](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/)   |       8 |                   401–408 |                 391–392 |
| [77](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/77/)   |       8 |                   409–416 |                 393–394 |
| [78](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/78/)   |       3 |                   416–418 |                     394 |
| [79](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/79/)   |       2 |                   418–419 |                 394–395 |
| [80](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/80/)   |       2 |                   420–421 |                     395 |
| [81](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/81/)   |       2 |                   422–423 |                     395 |
| [82](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/82/)   |       2 |                   423–425 |                     395 |
| [83](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/83/)   |       2 |                   425–426 |                     396 |
| [84](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/84/)   |       3 |                   427–428 |                     396 |
| [85](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/85/)   |       4 |                   429–432 |                 396–397 |
| [86](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/86/)   |       1 |                   432–433 |                     397 |
| [87](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/87/)   |       7 |                   433–439 |                 397–398 |
| [88](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/88/)   |       6 |                   439–445 |                 398–399 |
| [89](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/)   |      11 |                   445–454 |                 399–400 |
| [90](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/90/)   |       3 |                   454–457 |                     401 |
| [91](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/)   |      12 |                   457–467 |                 401–403 |
| [92](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/)   |      21 |                   468–483 |                 403–406 |
| [93](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/)   |       8 |                   483–487 |                 406–407 |
| [94](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/)   |      11 |                   488–497 |                 407–409 |
| [95](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/)   |       4 |                   497–501 |                 409–410 |
| [96](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/)   |      25 |                   502–517 |                 410–412 |
| [97](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/97/)   |       3 |                   518–520 |                     413 |
| [98](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/98/)   |       2 |                   521–522 |                     413 |
| [99](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/99/)   |       2 |                   522–523 |                 413–414 |
| [100](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/) |       3 |                   524–525 |                     414 |
| [101](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/101/) |       3 |                   526–527 |                     414 |
| [102](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/102/) |       3 |                   527–529 |                     415 |
| [103](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/103/) |       3 |                   530–532 |                     415 |
| [104](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/104/) |       4 |                   532–535 |                 415–416 |
| [105](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/) |       5 |                   535–538 |                     416 |
| [106](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/106/) |       3 |                   539–540 |                     417 |
| [107](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/107/) |      15 |                   541–549 |                 417–419 |
| [108](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/) |       3 |                   550–551 |                     420 |
| [109](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/109/) |       3 |                   552–554 |                     420 |
| [110](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/) |       3 |                   555–556 |                     421 |
| [111](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/111/) |       3 |                   557–558 |                     421 |
| [112](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/112/) |       3 |                   558–560 |                 421–422 |
| [113](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/113/) |       2 |                   560–561 |                     422 |
| [114](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/114/) |       2 |                   562–563 |                     422 |
| [115](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/115/) |       3 |                   564–565 |                     423 |
| [116](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/116/) |       2 |                   565–566 |                     423 |
| [117](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/117/) |       3 |                   567–569 |                 423–424 |
| [118](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/118/) |       4 |                   569–572 |                     424 |
| [119](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/119/) |       2 |                   572–574 |                     424 |
| [120](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/120/) |       2 |                   574–575 |                     425 |
| [121](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/121/) |       2 |                   576–577 |                     425 |
| [122](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/122/) |       3 |                   578–579 |                 425–426 |
| [123](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/123/) |       2 |                   580–581 |                     426 |
| [124](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/124/) |       6 |                   582–585 |                 426–427 |
| [125](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/) |       7 |                   585–590 |                 427–428 |
| [126](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/) |      23 |                   591–609 |            428–432, 455 |
| [127](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/127/) |      14 |                   610–619 |                 433–435 |
| [128](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/128/) |      16 |                   620–630 |                 435–437 |
| [129](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/129/) |      20 |                   631–635 |                 437–438 |
| [130](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/130/) |      20 |                   635–639 |                 438–439 |
| [131](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/131/) |      20 |                   640–644 |                 439–440 |
| [132](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/132/) |      16 |                   644–647 |                 440–441 |
| [133](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/133/) |       6 |                   648–652 |                     441 |
| [134](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/134/) |       6 |                   652–654 |                 441–442 |
| [135](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/135/) |      13 |                   655–664 |                 442–444 |
| [136](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/136/) |      16 |                   665–676 |                 455–457 |
| [137](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/) |      14 |                   677–687 |                 444–446 |
| [138](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/138/) |       3 |                   687–689 |                     446 |
| [139](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/139/) |       5 |                   689–692 |                     447 |
| [140](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/140/) |       5 |                   693–696 |                 447–448 |
| [141](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/141/) |       5 |                   697–700 |                 448–449 |
| [142](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/142/) |       6 |                   701–704 |                 449–450 |
| [143](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/143/) |       9 |                   705–713 |                 450–451 |

## Numbering

The URL ends in the mantra’s one-based reading position within its sukta. The JSON field `number` holds that position and `printed_number` holds the terminal number in the transcription. For example, the [second consecutive reading labelled 22 in 20.96](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/23/) has `number: 23` and `printed_number: 22`.

A `null` printed number marks an unnumbered stanza. This applies to 6.56.1, 15.16.2 and the 313 stanzas of kanda 11. The kanda 11 stanza counts also follow the separately numbered chapter. Some kanda 11 headings include an alternate sukta number, recorded in `alternate_sukta`. Kanda 15 subdivisions appear in `source_section` when the source gives a colon-separated heading.

The import removes ancillary numbering and typesetting labels and moves terminal numbers into metadata. It retains the source wording, accents, punctuation before the number and line breaks within each mantra.

## Reproduce the data

Maintainers can refresh this dataset using a sibling checkout of the private `scaraper` repository. From this dataset checkout, run `python3 ../scaraper/scripts/import_atharvaveda.py`. The importer checks the pinned source revision and its SHA-256 digest. It writes one JSON file per kanda in [editions/shaunaka/kandas](editions/shaunaka/kandas). The website reads these files during its Pages build.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../atharvaveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
