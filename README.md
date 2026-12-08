# Nihongo Study

A study app for Japanese: the 2,136 jōyō kanji, a word quiz, and 206 grammar points in the lesson order of *Minna no Nihongo* Shokyu I–II (lessons 1–50), all scheduled with FSRS spaced repetition.

Open `index.html` from any web host (GitHub Pages works). No account is needed. Progress is saved in your browser, so use **Options → Export backup** now and then; a backup can be imported on another device.

The grammar explanations, example sentences and exercises were written for this app and are not taken from the textbook. The page counts visits with [GoatCounter](https://www.goatcounter.com/) (no cookies, nothing personal), so we can see whether the app is being used. Study progress never leaves your browser.

Use **Report a problem** on any exercise if something looks wrong.

Data: KANJIDIC2 and JMdict (EDRDG, CC BY-SA 4.0), JLPT lists by Jonathan Waller (CC BY), FSRS via ts-fsrs (MIT), romaji input via WanaKana (MIT).

## Editing the grammar

The grammar content lives in `source/grammar/l01-10.txt` … `l41-50.txt`, one line per item:

- `L 14` starts a lesson; `@ title | subtitle` starts a grammar point; `= …` is the explanation; `e japanese | english` is an example.
- `c sentence with ＿＿ | right / wrong / wrong / wrong | english` is a multiple-choice item (the first option is the right one).
- `t sentence with ＿＿ | answer / other accepted answer | english` is a typed item.
- `o piece / piece / piece | english` is a put-in-order item.
- Furigana are written `漢字[かんじ]`.

Rebuild `data/grammar.json` with `python3 source/tools/build_grammar.py` (it checks every item and reports problems).
