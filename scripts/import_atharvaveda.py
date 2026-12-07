"""Extract the 20 Shaunaka kandas from a pinned Sanskrit Wikisource transcription."""

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


EDITION = Path(__file__).resolve().parents[1] / "editions" / "shaunaka"
DIGEST = "72dedef46279b472b6b678508345eb7a0e202d12f518609816ae815ceec0f4ee"
BOOK = re.compile(r"^== काण्डम् - ([0-9]+)\s*$", re.MULTILINE)
HYMN = re.compile(r"^=== सूक्तम् - ([^\n]+)$", re.MULTILINE)
ADDRESS = re.compile(r"(?:(?P<book>\d+)\.)?(?P<hymn>\d+)(?::(?P<section>\d+))?(?:_\[(?P<alternate>\d+)\])?")
ENDING = re.compile(r"(?P<danda>[।॥]+)\s*(?P<number>[०-९]+)\s*[।॥]*$")
ANNOTATION = re.compile(r"\{\s*\d+\s*\}|\[\s*\d+\s*\]")
# These two stanzas have no terminal number in the revision.
UNNUMBERED = {(6, 56, 1), (15, 16, 2)}


def fetch(source):
    query = urlencode({
        "action": "query", "format": "json", "formatversion": 2, "prop": "revisions",
        "revids": source["revision_id"], "rvprop": "ids|content", "rvslots": "main",
    })
    request = Request("https://sa.wikisource.org/w/api.php?" + query, headers={
        "User-Agent": "VedicScriptures/1.0 (https://github.com/vedicscriptures/atharvaveda; vedic.scriptures@outlook.com)"
    })
    with urlopen(request, timeout=90) as response:
        page, = json.load(response)["query"]["pages"]
    revision, = page["revisions"]
    text = revision["slots"]["main"]["content"]
    if (page["title"] != source["title"] or revision["revid"] != source["revision_id"]
            or hashlib.sha256(text.encode("utf-8")).hexdigest() != DIGEST):
        raise ValueError("Unexpected Wikisource revision or content digest")
    return text


def read_stanzas(body, book, hymn, section, verses):
    pending = []
    # The extra empty line closes the final unnumbered paragraph of kanda 11.
    for raw in [*body.splitlines(), ""]:
        line = raw.strip()
        ordinal = len(verses) + 1
        location = (book, hymn, ordinal)
        printed = None
        if line:
            if line in {"Half", "[note CORRIGENDA ed. ŚPP]"}:
                continue
            line = ANNOTATION.sub("", line).strip()
            if not line:
                continue
            if re.search(r"[a-zA-Z<>\[\]{}=]", line):
                raise ValueError(f"Unexpected markup at {location}: {line}")
            ending = ENDING.search(line)
            # An internal २ marker precedes the closing line numbered ४५.
            if ending and not (location == (9, 6, 45) and ending["number"] == "२"):
                printed = int(ending["number"])
                line = line[:ending.end("danda")]
            pending.append(line)
            if printed is None:
                continue
        elif not pending or (book != 11 and location not in UNNUMBERED):
            continue

        record = {"number": ordinal, "printed_number": printed, "text": "\n".join(pending)}
        if section is not None:
            record["source_section"] = section
        verses.append(record)
        pending = []
    if pending:
        raise ValueError(f"Unterminated stanza in {book}.{hymn}")


def extract(text):
    poem = text.split("</span></poem>", 1)[0]
    divisions = BOOK.split(poem)
    books = []
    for label, body in zip(divisions[1::2], divisions[2::2]):
        number = int(label)
        if number != len(books) + 1:
            raise ValueError(f"Out-of-order kanda {number}")
        headings = HYMN.split(body)
        hymns = []
        for heading, block in zip(headings[1::2], headings[2::2]):
            m = ADDRESS.fullmatch(heading.strip())
            if not m or (m["book"] and int(m["book"]) != number):
                raise ValueError(f"Invalid heading {heading} in kanda {number}")
            hymn = int(m["hymn"])
            section = int(m["section"]) if m["section"] else None
            if hymn == len(hymns) + 1:
                record = {"number": hymn, "mantras": []}
                if m["alternate"]:
                    record["alternate_sukta"] = int(m["alternate"])
                hymns.append(record)
            elif hymn != len(hymns) or section is None:
                raise ValueError(f"Unexpected sukta sequence at {number}.{heading}")
            read_stanzas(block, number, hymn, section, hymns[-1]["mantras"])
        if not hymns or not all(h["mantras"] for h in hymns):
            raise ValueError(f"Empty sukta or kanda in {number}")
        books.append({"number": number, "sukta_count": len(hymns),
                      "mantra_count": sum(len(h["mantras"]) for h in hymns), "suktas": hymns})
    return books


def main():
    edition = json.loads((EDITION / "edition.json").read_text(encoding="utf-8"))
    books = extract(fetch(edition["source"]))
    for key, total in (("kanda_count", len(books)), ("sukta_count", sum(b["sukta_count"] for b in books)),
                       ("mantra_count", sum(b["mantra_count"] for b in books))):
        if edition[key] != total:
            raise ValueError(f"{key} should be {edition[key]}, found {total}")
    directory = EDITION / "kandas"
    directory.mkdir(exist_ok=True)
    for book in books:
        path = directory / f"{book['number']:02d}.json"
        if path.exists():
            previous = json.loads(path.read_text(encoding="utf-8"))
            fresh = {(h["number"], m["number"]): m for h in book["suktas"] for m in h["mantras"]}
            for hymn in previous["suktas"]:
                for verse in hymn["mantras"]:
                    key = hymn["number"], verse["number"]
                    if fresh.get(key, {}).get("text") != verse["text"]:
                        if "translations" in verse:
                            raise ValueError(f"Review translations for changed mantra {book['number']}.{key[0]}.{key[1]}")
                        continue
                    for field in ("iast", "translations"):
                        if field in verse:
                            fresh[key][field] = verse[field]
        path.write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
