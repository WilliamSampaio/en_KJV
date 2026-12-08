# 📖 King James Version in JSON

> **8** This book of the law shall not depart out of thy mouth; but thou shalt meditate therein day and night, that thou mayest observe to do according to all that is written therein: for then thou shalt make thy way prosperous, and then thou shalt have good success.
>
> **9** Have not I commanded thee? Be strong and of a good courage; be not afraid, neither be thou dismayed: for the LORD thy God *is* with thee whithersoever thou goest.
>
> — **Joshua 1:8-9** (KJV)

The 66 books of the **King James Version (KJV)**, in the standard 1769 text, as simple JSON files for apps,
websites and research.

**1,189 chapters · 31,102 verses**

🌍 This repository is part of **[Holy Dataset](https://github.com/WilliamSampaio/holy-dataset)**, which brings all the translations together. Contributions are welcome!

## 🚀 Get started

1. **[Download en_KJV.zip](https://github.com/WilliamSampaio/en_KJV/raw/master/en_KJV.zip)**, with the whole Bible.
2. Extract it. The files are in the `data/` folder.
3. Open a chapter. John 3, for example, is `data/43_3.json`.

To use a single chapter, you don't need to download everything:

```
https://raw.githubusercontent.com/WilliamSampaio/en_KJV/master/data/43_3.json
```

## 🗂️ How the files work

Each chapter is a file named `BOOK_CHAPTER.json`. The book always has two digits, from `01` (Genesis) to
`66` (Revelation).

| File | Content |
|---|---|
| `data/00.json` | Index: name and number of chapters of each book |
| `data/01_1.json` | Genesis 1 |
| `data/19_23.json` | Psalm 23 |
| `data/66_22.json` | Revelation 22 |

In each chapter, `verses` lists the verses in order:

```json
{
  "book": "John",
  "chapter": 3,
  "verses": ["There was a man of the Pharisees, named Nicodemus, a ruler of the Jews:", "..."]
}
```

The list starts at zero, so verse 16 is `verses[15]`.

Psalm titles (such as "A Psalm of David"), the Hebrew letters of Psalm 119, the notes at the end of the
epistles and footnotes are not included.

<details>
<summary><strong>See the number of each book</strong></summary>

| No. | Book | No. | Book | No. | Book |
|---|---|---|---|---|---|
| 01 | Genesis | 23 | Isaiah | 45 | Romans |
| 02 | Exodus | 24 | Jeremiah | 46 | 1 Corinthians |
| 03 | Leviticus | 25 | Lamentations | 47 | 2 Corinthians |
| 04 | Numbers | 26 | Ezekiel | 48 | Galatians |
| 05 | Deuteronomy | 27 | Daniel | 49 | Ephesians |
| 06 | Joshua | 28 | Hosea | 50 | Philippians |
| 07 | Judges | 29 | Joel | 51 | Colossians |
| 08 | Ruth | 30 | Amos | 52 | 1 Thessalonians |
| 09 | 1 Samuel | 31 | Obadiah | 53 | 2 Thessalonians |
| 10 | 2 Samuel | 32 | Jonah | 54 | 1 Timothy |
| 11 | 1 Kings | 33 | Micah | 55 | 2 Timothy |
| 12 | 2 Kings | 34 | Nahum | 56 | Titus |
| 13 | 1 Chronicles | 35 | Habakkuk | 57 | Philemon |
| 14 | 2 Chronicles | 36 | Zephaniah | 58 | Hebrews |
| 15 | Ezra | 37 | Haggai | 59 | James |
| 16 | Nehemiah | 38 | Zechariah | 60 | 1 Peter |
| 17 | Esther | 39 | Malachi | 61 | 2 Peter |
| 18 | Job | 40 | Matthew | 62 | 1 John |
| 19 | Psalms | 41 | Mark | 63 | 2 John |
| 20 | Proverbs | 42 | Luke | 64 | 3 John |
| 21 | Ecclesiastes | 43 | John | 65 | Jude |
| 22 | Song of Solomon | 44 | Acts | 66 | Revelation |

</details>

## 💻 Examples

Both print John 3:16.

**Python**, in the folder that contains `data/`:

```python
import json
import re

with open('data/43_3.json', encoding='utf-8') as file:
    chapter = json.load(file)

verse = chapter['verses'][15]
print(re.sub(r'<[^>]+>', '', verse))  # remove the formatting
```

**JavaScript**, straight from the web:

```js
const url =
  'https://raw.githubusercontent.com/WilliamSampaio/en_KJV/master/data/43_3.json';

fetch(url)
  .then((response) => response.json())
  .then(({ verses }) => console.log(verses[15].replace(/<[^>]+>/g, '')));
```

## ✨ Text formatting

The only markup is `<em>`, the italics that mark words added by the translators. Want plain text? Remove
the tags, as in the examples above.

## 🔎 Found an error?

[Open an issue](https://github.com/WilliamSampaio/en_KJV/issues) with the reference (for example, "John 3:16"), the current text and the
correct text. If you can, tell us which edition you checked. Spelling varies between KJV editions.

To check the files after a change, use Python 3.12 or later, with nothing else to install:

```sh
python -m unittest
```

## ⚖️ Source and copyright

The text comes from [eBible.org](https://ebible.org/find/details.php?id=eng-kjv2006), downloaded on
2026-12-08 and converted with [`build.py`](build.py), which also joins 13 words that the source splits in
two (such as "can not" in Acts 4:16).

eBible.org lists it as public domain. In the United Kingdom, printing the KJV or importing printed copies
requires permission.
