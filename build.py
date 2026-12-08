"""Build data/ and en_KJV.zip from the eBible.org USFM files.

Usage: python build.py eng-kjv2006_usfm.zip DATE

Download the source from https://ebible.org/Scriptures/eng-kjv2006_usfm.zip.
DATE is the date of that download, stored in data/00.json as given.

sha256 of the file used on 2026-12-08:
78f16ccdd16a03866285e103a0bb147480efaab6466d345e6de26a6cf0486d92
"""

import json
import re
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'

# Words split in two by the source: (book, chapter, verse): (wrong, right).
FIXES = {
    ('Acts', 4, 16): ('can not', 'cannot'),
    ('Acts', 4, 20): ('can not', 'cannot'),
    ('Acts', 5, 39): ('can not', 'cannot'),
    ('Colossians', 3, 17): ('what soever', 'whatsoever'),
    ('Colossians', 3, 23): ('what soever', 'whatsoever'),
    ('1 Timothy', 2, 7): ('Where unto', 'Whereunto'),
    ('1 Timothy', 5, 25): ('can not', 'cannot'),
    ('1 Timothy', 6, 12): ('where unto', 'whereunto'),
    ('2 Timothy', 1, 11): ('Where unto', 'Whereunto'),
    ('2 Timothy', 2, 9): ('Where in', 'Wherein'),
    ('2 Timothy', 2, 13): ('can not', 'cannot'),
    ('Hebrews', 6, 17): ('Where in', 'Wherein'),
    ('Hebrews', 9, 5): ('can not', 'cannot'),
}


def clean(text):
    """Convert one USFM verse to plain text with <em> for added words."""
    text = re.sub(r'\\f .*?\\f\*', '', text, flags=re.S)  # footnotes
    text = re.sub(r'\\\+?w ([^|\\]*)(?:\|[^\\]*)?\\\+?w\*', r'\1', text)
    text = re.sub(r'\\\+?add\*', '</em>', text)
    text = re.sub(r'\\\+?add ', '<em>', text)
    text = re.sub(r'\\\+?(?:nd|wj)(?:\*| )', '', text)
    text = re.sub(r'\\(?:p|q1|b)\b', ' ', text)
    text = text.replace('¶', ' ')
    # Keep spaces outside the tags.
    text = re.sub(r'<em>(\s+)', r'\1<em>', text)
    text = re.sub(r'(\s+)</em>', r'</em>\1', text)
    text = re.sub(r'\s+', ' ', text).strip()
    if '\\' in text:
        raise ValueError(f'unknown marker: {text}')
    return text


def parse(usfm):
    """Return the book name and its chapters, each a list of verses."""
    name = re.search(r'\\h (.+)', usfm)[1].strip()
    # Psalm titles, Psalm 119 letters and epistle subscriptions.
    usfm = re.sub(r'\\(?:d|s1) [^\n]*', '', usfm)
    chapters = []
    for number, chapter in enumerate(re.split(r'\\c \d+', usfm)[1:], 1):
        parts = re.split(r'\\v (\d+) ', chapter)
        if [int(n) for n in parts[1::2]] != list(range(1, len(parts) // 2 + 1)):
            raise ValueError(f'{name} {number}: unexpected verse numbers')
        chapters.append([clean(verse) for verse in parts[2::2]])
    return name, chapters


def main(source, date):
    with ZipFile(source) as file:
        names = sorted(n for n in file.namelist() if n.endswith('.usfm'))
        books = [parse(file.read(n).decode('utf-8-sig')) for n in names]
    if len(books) != 66:
        raise ValueError(f'expected 66 books, found {len(books)}')

    chapters_of = dict(books)
    for (name, chapter, verse), (wrong, right) in FIXES.items():
        verses = chapters_of[name][chapter - 1]
        if verses[verse - 1].count(wrong) != 1:
            raise ValueError(f'{name} {chapter}:{verse}: fix does not apply')
        verses[verse - 1] = verses[verse - 1].replace(wrong, right)

    DATA.mkdir(exist_ok=True)
    index = {
        'bible': 'King James Version',
        'slug': 'KJV',
        'lang': 'en',
        'url_from': 'https://ebible.org/find/details.php?id=eng-kjv2006',
        'scraping_date': date,
        'books': {},
    }
    for number, (name, chapters) in enumerate(books, 1):
        index['books'][f'{number:02d}'] = [name, len(chapters)]
        for chapter, verses in enumerate(chapters, 1):
            data = {'book': name, 'chapter': chapter, 'verses': verses}
            path = DATA / f'{number:02d}_{chapter}.json'
            path.write_text(json.dumps(data), encoding='utf-8')
    (DATA / '00.json').write_text(json.dumps(index, indent=4), encoding='utf-8')

    with ZipFile(ROOT / 'en_KJV.zip', 'w', ZIP_DEFLATED) as file:
        for path in sorted(DATA.iterdir()):
            file.write(path, f'data/{path.name}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
