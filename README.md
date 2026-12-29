# cd32-powerdrive-doc

**Power Drive** (Rage Software for US Gold) on the **Amiga CD32** — one `MODE1/2352` track of **38,133 sectors, 68.39 % of them zero**, holding 161 files: a 1992 rally game in **135 RNC ProPack files that close 135 of 135**, six cars in **583 headerless frames of 240 × 150 × 5 bitplanes with a 32-colour palette each** (89.73 % of the bytes, dated December 1994), an 820-frame intro, a studio whose name is on the disc only as twelve pictures, a PC's PKZIP whose two members are the disc's own files, and **three clocks in one directory**. It is the **fourth disc stamped on the afternoon of 21 December 1992** — by Myth's preparer, Myth's ISOCD 1.04 and Myth's 50.000000-MiB hole — and the first on which the stuck clock is proved from inside the image: a volume cut at 15:14 indexes a directory written at 19:17 the same day, a second day begins fourteen seconds after the first, and 161 of 162 records carry an even second. The boot is a seven-byte script, a 440-byte hunk that reads the same 99 KB file twice through `dos.library`, and a raw loader that copies itself to $28000 and turns out to be a four-device library. **Akiko drives the CD and the NVRAM through base registers, and the chunky-to-planar port is untouched — checked, for the first time on any of twenty discs, in the register-relative form an absolute scan cannot see.** Nothing on the disc is chunky.

The disc image, the extracted files, the unpacked files and every render stay out of the repository; the chapters cite the owner's confirmation of the two renders that were sent (a car head-on and mid-rotation) and of two screens. `notes/` holds the tool outputs the chapters cite, checked clean of paths.

| | |
|---|---|
| title / publisher / studio | `PowerDrive` (PVD volume id) / `USGOLD` (PVD publisher) / **Rage Software** on screen: `©1994 RAGE SOFTWARE LTD.` with `©1994 U.S. GOLD LTD.`, then the two logos (seen running in [pc-powerdrive](https://github.com/vs-sr-dev/pc-powerdrive)). **Denton Designs** in the files: a 320 × 200 × 8-plane logo in `denton3..6.bit`, `fullneon.bit`, `offneon.bit` and the six slots of `dendes.bin`, not shown at the start; neither name was found as plain text |
| preparer / tool | `Rob Northen Computing, UK … ISOCD 1.04 by Pantaray, Inc. USA` — Myth's string in mixed case |
| track / sectors | 1 × `MODE1/2352`; 38,133 raw (89,688,816 B) / 37,983 declared; 26,078 zero-user sectors (68.39 %); 25,600-sector hole = 50.000000 MiB at LBA 22; 2 malformed sectors at the dump's tail |
| files / bytes | 161 in 1 directory; 25,080,102 B (32.24 % of the volume); 161 distinct SHA-1; 0 cross another repository |
| coverage | before: specified 2 / opaque **159** (99.72 %); after seven probes and a pass with controls: specified 4 / decoded 135 / derived 22 / **opaque 0** |
| the game of 1992 | 135 RNC method 1, 1,626,621 → 8,533,036 B (× 5.246); 59 unpack to 320 × 256 × 5 screens; `walt` 95,188 B raw at $1000; `rmenus` 103,232 B raw at $155000 |
| the cars of 1994 | 7 pairs: 139 + 82 + 83 + 80 + 82 + 117 = 583 frames of 22,528 B (240 × 150 × 5 + 28 = 11 sectors) and 820 of 11,264 (224 × 80 × 5 + 64); one 96-byte RGB888 palette per frame; `MINI COOPER S` … `TOYOTA CELICA TURBO 4WD` with prices in the menu table |
| the boot | `s/startup-sequence` → `rally` (440 B, `dos.library`, `rboot.bin` twice) → `rboot.bin` (99,510 B raw → $28000; CD driver → $120000; `gmusic`/`music` → $178800) → `rmenus` @ $155000 → `walt` @ $1000, entry $106BC |
| Akiko | drive: 3 `lea $B80000,a5`, 46 + 45 walked accesses to `$04 $08 $10 $14 $18 $19 $1A $1D $1F $20 $24`; NVRAM: 2 `lea $B80030,a2`, 34 accesses; C2P: **0** absolute, **0** register-relative, 94 `$38`/`$3C` candidates all closed; `$C0DE0000`: 0 as code, 6 as bitmap bytes |
| the clocks | 1984-02 ×3 (the programs; the same stamps inside the ZIP); **1992-12-21 ×53 + `s/`, 1992-12-22 ×92**; 1994-12 ×13; `.TM` © 1993; dump 1996-12-24; 161 of 162 seconds even |
| the text | 121 records × 5 pointers (EN FR DE ES IT); 39 all-shared; FR/DE/ES/IT share EN's pointer in 48/46/40/41; the whole table published |
| the sound | no audio track; 12 + 15 = 27 IFF 8SVX inside two Oktalyzer players, all 8,363 Hz, 8.86 s of samples, every `NAME` a `.WAV` |
| the year cell | **1994/1995**: the PVD's 1992 falsified by the `.TM`; content to 1994-12-15; the ZIP's name, if a date, 1995-02-10 |
| tools | 796 inherited (619 PC, 0 differing; 177 CD32; 15 collisions decided one by one, 7 brought in as `cd32*.py`), 3 new (`pdframes.py`, `pdmenus.py`, `svxinside.py`), 2 grown (`akiko2.py --follow`, `coverage.py`); every selftest green with `PYTHONIOENCODING` unset |

| chapter | |
|---|---|
| [01 — What this is](docs/01-what-this-is.md) | the object, the four denominators, the coverage table before and after |
| [02 — The technical sheet](docs/02-the-technical-sheet.md) | every row a command |
| [03 — The boot chain and Akiko](docs/03-the-boot-chain-and-akiko.md) | `rally` read whole; `rboot.bin`'s self-copy and its four drivers; `rmenus` and `walt`; the three Akiko columns and the fourth look |
| [04 — The clocks](docs/04-the-clocks.md) | three clocks; the fourth disc of 21 December 1992 and its second day; the even seconds; the ZIP; the year cell |
| [05 — The formats](docs/05-the-formats.md) | RNC 135 of 135; the frames' geometry from the bytes and a render; `usg`; the twelve logo screens; the 59 backdrops; nothing chunky |
| [06 — The text and the sound](docs/06-the-text-and-the-sound.md) | the five-pointer records and the whole table; the cars and their prices; 27 samples and their names |
| [07 — The indices, the tools, the predictions and the calibration](docs/07-the-indices-the-tools-the-predictions-and-the-calibration.md) | the two indices updated and pushed; the fifteen collisions; the coverage repair with controls; the hunches scored; the fifty-first term |

Documents in English; the tools are Python 3 (standard library, plus Capstone for `akiko2.py --follow` and `dis68k.py`, PIL and numpy for the renders and the lag scans). The shared platform checklist is [cd32-platformnotes-doc](https://github.com/vs-sr-dev/cd32-platformnotes-doc); the family index is [cd32-gamelist-doc](https://github.com/vs-sr-dev/cd32-gamelist-doc).
