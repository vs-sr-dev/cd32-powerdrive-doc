# 06 — The text and the sound: 121 menu items in five languages through five pointers each, the six cars named with their prices, `PAROLA DORDINE` and `GIONRO`, and twenty-seven Oktalyzer samples named after `.WAV` files

*Measure: `python tools/pdmenus.py _work/unpacked/rmenus.rnc.unp --table` (notes/pdmenus.txt); `xxd -s 0x17F60 -l 0x140 _work/unpacked/rmenus.rnc.unp` and `xxd -s 0x18100 -l 0x180 …` (the hex the model was read from); `python tools/cd32strs.py _work/unpacked/rmenus.rnc.unp --min 4 --grep '\.(rnc|bin|bit)'`; `python tools/svxinside.py _work/unpacked/music.rnc.unp _work/unpacked/gmusic.rnc.unp` (notes/svxinside.txt); `python tools/hunkinfo.py …` (notes/hunk-music.txt).*

## 1. The model, from the hex dump

The pre-briefing saw `ENGLISH`, `FRANCAISES`, `DEUTSCHE`, `ESPANOL`, `ITALIANO` at +58 from each other and `REPAIR / REPAIR / REPARA / RIPARA` at +8, and called it a table of fixed 8-byte slots. It is not. The dump at 0x18140 of the unpacked `rmenus` (loaded at $155000, chapter 03) reads:

```
18140  0000 001c 00e0 009c 0000 0000 0601 ffff ffff ffff 0000 0001 0012
       0016 d16e  0016 d16e  0016 d176  0016 d17e  0016 d186
1816e  20 52 45 50 41 49 52 ff   " REPAIR" 0xFF
18176  20 52 45 50 41 49 52 ff   " REPAIR" 0xFF
1817e  20 52 45 50 41 52 41 ff   " REPARA" 0xFF
18186  20 52 49 50 41 52 41 ff   " RIPARA" 0xFF
```

A menu item is a record — a word and a position (`00E0 009C`: x 224, y 156), a navigation word (`0601`), three `FFFF` links, a flag, a width (`0012`) — ending in **five big-endian longwords that are absolute addresses of the item's label in English, French, German, Spanish and Italian**, in the order the five language names are listed at 0x17F94. `$16D16E − $155000 = 0x1816E`: the English label. Each label is printable bytes ending in `0xFF`, usually with a leading space. The "8-byte slot" was six letters, a space and the terminator. And **when two languages share a word, the record carries the same pointer twice**: English and French `REPAIR` are both `$16D16E`; German has its own copy of the same word at `$16D176`. Identity across languages is a fact of the pointers, and the reader counts it that way.

`pdmenus.py` finds every maximal run of consecutive longwords that point inside the image at a `0xFF`-terminated printable label, keeps the runs of **exactly five** as records, and sets the others aside as tables (a run of one is the code's own reference to a string; 243 of those). Its selftest carries a two-record synthetic image, a six-pointer table that must not be a record, a wrong base that must find nothing. On the object:

| | |
|---|---|
| records of five language pointers | **121** (image offsets 0x151B4 … 0x18566; labels 0x151C8 … 0x1859C) |
| records whose five pointers are one and the same | **39** — numbers (`000000000`, `$27000`, `AAA`), car names, `CREDITS`, `XX%`, `00:00:00` |
| distinct labels per language | EN 116, FR 116, DE 116, ES 115, IT 115 |
| blank label per language | 1 each (one record's five labels are all empty) |
| pointer shared with English | FR **48**, DE **46**, ES **40**, IT **41** of 121 |
| pointer tables set aside | 6, of 8, 40, 7, 7, 10 and 8 pointers |

The five language-name records themselves (` ENGLISH `, `FRANCAISES` …) point one byte *before* their label — at the `0xFF` that ends the previous one — so the reader, which requires a printable first byte, leaves them out; they are five more records of the same shape with the label untranslated, and they are noted rather than forced into the count.

The 40-pointer table is the placings screen: eight rows `1     N AAA   000.00   PTS:L` … `8     N HHH   000.00   PTS:L` and their suffixes; the 10-pointer table is the course-record line and its time; the 8-pointer table is `PLA` … `PLH`. **The two 7-pointer tables are the cars**: a dash line and six names, then a dash line and six prices —

| car | price |
|---|---|
| `MINI COOPER S` | 25000 |
| `FIAT CINQUECENTO TURBO` | 27000 |
| `RENAULT CLIO WILLIAMS` | 34000 |
| `VAUXHALL ASTRA GSI 16V` | 38000 |
| `FORD ESCORT RS COSWORTH` | 62000 |
| `TOYOTA CELICA TURBO 4WD` | 65000 |

— which are the six file stems of chapter 05 (`min`, `fia`, `cli`, `ast`, `cos`, `cel`, and the 1992 `cossie` for the Escort) with their full names, and the order of the file `mini`, `fiat`, `clio`, `astra`, `cossie`, `celica` in `rmenus`'s load table (chapter 03) is the price order. One record spells `FIAT CINQUENCENTO TURBO` in all five languages, the table spells it `CINQUECENTO`.

## 2. The five columns

The whole table is in notes/pdmenus.txt; it is the user interface of a 1994 rally game and there is nothing in it to withhold. The shape of the localisation, from the 121 rows: menus (`GAME OPTIONS` / `OPTIONS DU JEU` / `SPIELOPTIONEN` / `OPCIONES` / `OPZIONI DI GIOCO`; `START GAME` / `DEBUT DU JEU` / `SPIELBEGINNEN` / `COMIENZA JUEGO` / `AVVIA  GIOCO`; `PRACTICE` / `ENTRAINEMENT` / `UBEN` / `ENSAYO` / `ALLENAMENTO`; `TIME TRIAL` / `LA MONTRE` / `ZEITFAHREN` / `CONTRARELOJ` / `CALCOLO TM`), the garage (`VEHICLE COMPONENT CHECK`, `ENGINE DAMAGE`, `TYRE DAMAGE`, `SHOCK DAMAGE`, `GEARTRAIN DAMAGE`, `SPOTLIGHT DAMAGE`, each with `XX%` and a `REPAIR` button), the economy (`ENTRY FEE`, `FUNDS`, `COST`, `BUY`, `BONUS`, `QUALIFICATION BONUS`), the results (`YOU FINISHED 1ST`, `YOU HAVE FAILED` / `TO  QUALIFY`, `CONGRATULATIONS` / `YOU ARE THE NEW` / `WORLD  CHAMPION`, `YOUR COMBINED TIME WAS....`), the options (`CNTRL   ROTATIONAL`, `SOUND FX       ON`, `MUSIC          ON`, `PLAYERS        1`, `GUIDES        OFF`), and the event words (`ROUND`, `EVENT`, `DAY`, `NIGHT`, `RALLY CROSS`, `SKILL TEST`).

The translations are a period piece and are quoted as bytes: the first screen already offers `FRANCAISES` for *Français* (an adjective, in the feminine plural) and `DEUTSCHE` for *Deutsch*, beside `ESPANOL` and `ITALIANO`, which are right but for the tilde; Italian `PAROLA DORDINE` for password (no apostrophe in the character set), `GIONRO` for `DAY`, `GIOCATOR` for player, `CALCOLO TM` for time trial, `QUAIFICARTI BONUS`; Spanish `JENHORABUENA`, `HASLLEGADO 2ND`, `CAILIFICATION ZEIT` (a German word in the Spanish column); German `GLUCKENWUNSCH`; French `KILOMETRAGE` for course record. Two rows are English in the Italian column (`YOU FINISHED 1ST`, `YOU FINISHED 2ND`), which is where the 41 shared pointers come from beside the numbers. No accented letter anywhere: the labels are ASCII 0x20–0x7E, and `CONTRASENA`, `UBEN`, `WAHLEN` are what the font had.

`rmenus` also carries every file name the game loads — 132 `.rnc` (one twice) in one list and the 21 files of 1994 in another (chapter 03) — so the menu program is the game's table of contents as well as its text.

## 3. The sound: no audio track, and two players with the samples inside

There is no Red Book track: one `MODE1/2352` track is the whole disc. There is no `M.K.` on the disc either — `music.rnc` and `gmusic.rnc` unpack to **AmigaDOS hunk files of one CODE hunk each, 58,668 and 59,732 bytes, zero relocations**, and inside the code hunk, by the `FORM…8SVX` magic and nothing else:

| player | `FORM 8SVX` | rate | body bytes | seconds | first at | names |
|---|---:|---:|---:|---:|---:|---|
| `music` | **12** | 8,363 Hz, all | 34,708 | **4.15** | +22,744 | `kevtar.wav`, `TATA.WAV`, `slapbass.wav`, `BASSDRUM.WAV`, `CLOSED_H.WAV`, `BRUCE_DR.WAV`, `DEEPSYNT.WAV`, `SOLARSTA.WAV`, `TILGHSYN.WAV`, `BUDDYBAS.WAV`, `5THCOMBO.WAV`, `HORN2.WAV` |
| `gmusic` | **15** | 8,363 Hz, all | 39,370 | **4.71** | +18,832 | `BASDRUM.WAV`, `HIHAT.WAV`, `CONGA.WAV`, `CONSLAP.WAV`, `SNDRUM.WAV`, `TOMS.WAV`, `NEP1.WAV`, `FLEXGUIT.WAV`, `PEP2.WAV`, `SYN_BASS.WAV`, `LOOPEG.WAV`, `SKID1.WAV`, `GRVSKID1.WAV`, `BANG.WAV`, `HORN2.WAV` |

**27 samples, 74,078 body bytes, 8.86 seconds of 8-bit PCM at 8,363 Hz**, every one with `oneShotHiSamples` 0, one octave, compression 0 and volume 65536 in its `VHDR` — and every one with a `NAME` chunk holding a `.WAV` file name and an `ANNO` chunk reading **`Oktalyzer V1.1`**. Oktalyzer is an eight-channel Amiga tracker; the `.WAV` names, three of them 8.3 upper-case, say the samples came in through a PC, as the ZIP and the FAT stamps of chapter 04 say the programs did. The pre-briefing's "three `FORM`s each" was the first three offsets `hunkinfo` happened to print; the census is twelve and fifteen. Two names are `HORN2.WAV` in both players — the car horn — and `gmusic`'s `SKID1`, `GRVSKID1`, `BANG` are effects, so the *g* is the game: `music` is the menu tune with a synth bass and a guitar, `gmusic` the in-game set with the drums and the crashes. The player code before the samples (18,832 and 22,744 bytes) was not read; the main line in `rboot.bin` calls it at $2D3EC with d0 = 6 after unpacking `music.rnc` at $178800 (chapter 03), and the second player is loaded to the same address, which is how one tune at a time is done with no memory to spare.

The seconds are of sample data, not of music: a tracker plays 8.86 seconds of samples for as long as the pattern data says, and the pattern data is inside the code hunk with no marker to count it by.
