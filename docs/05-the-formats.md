# 05 — The formats: 135 RNC files that all close, six cars in 583 frames of five bitplanes at 240 × 150 with a palette each, an 820-frame intro at 224 × 80, a studio's name that exists only as twelve pictures, and nothing chunky anywhere

*Measure: `python _work/rncall.py` driving `tools/rnc.py` on every file that begins `RNC\x01` (notes/rnc-census.txt); `python tools/hunkinfo.py` (notes/hunk-*.txt); `python tools/pdframes.py census _work/files` (notes/pdframes-census.txt); `python tools/pdframes.py probe _work/files/astdat.bin 22528` and `… usgdat.bin 11264` (notes/pdframes-probe-*.txt); `python _work/frameprobe.py` (notes/frameprobe.txt); `python _work/lagscan.py astdat.bin 22528 600`, `… denton3.bit 64000 8500` (notes/lagscan-ast.txt); `python _work/usgfull.py` (notes/usgfull.txt); `python _work/dendes.py` (notes/dendes.txt); `python tools/pdframes.py render …` and `python tools/cd32planar.py …` into `_work/render/` (not published); `python tools/coverage.py tree --root _work/files` and `--root _work/unpacked` (notes/coverage-files.txt, coverage-unpacked.txt).*

The buckets, as the collection keeps them. ISO 9660 / ECMA-119 and the MODE1 sector (ECMA-130) are public and were read by the PC line's tools; the AmigaDOS hunk format is Commodore's, published; IFF 8SVX is Electronic Arts' IFF-85 with Commodore's form, published; ZIP is PKWARE's APPNOTE. RNC ProPack is Rob Northen's, unpublished, decoded by third parties, and `rnc.py` is the CD32 line's reader — cited, not re-derived. The frames, the `.bit` screens, the backdrops and the two raw programs have no format at all: their layouts are this session's, read from hex dumps and lag measurements, and closed by a render the owner recognised.

## 1. RNC ProPack method 1: 135 of 135

Every file that begins `RNC\x01` — **135 by magic, 135 by extension, the same set** — has the 18-byte header (method 1, u32 unpacked, u32 packed, u16 CRC of each, leeway, chunk count) with the packed length equal to the file length minus 18, and **135 of 135 unpack with both CRCs correct**: 1,626,621 → **8,533,036 bytes, × 5.246**. The largest packed is `rmenus.rnc` (37,637 → 103,232), then `walt.rnc` (32,706 → 95,188); the smallest is `sarea1.rnc` (437 → 26,136, × 59.8: a nearly empty screen). The ratio is high because most of the payload is planar graphics with long zero runs; the platform notes' section 5 keeps the per-disc ratios and this one goes there as the highest of the RNC discs listed (Dragonstone's 84 files are the nearest census: 84 of 91 files RNC there, 135 of 161 here).

The preparer field names the author of RNC; Myth, by the same preparer, used Bytekiller under `DAVE`. Here the packing and the mastering agree on a name, and the collection's rule stands anyway: the field follows the mastering house, the cruncher follows the developer — the two coincide on this disc because the developer was given the mastering house's tool, or chose it; the bytes say only that both names are Rob Northen's.

What the 135 hold, by shape after unpacking:

| shape | files | what |
|---|---:|---|
| **51,200 bytes exactly** = 320 × 256 × 5 planes | **59** | the 50 `f*` stage backdrops (`farizo2`…`fssnw`), `credits`, `enda`, `endb`, `main`, `options`, `sel`, `shaust2`, `wire`, `xopt` — full screens |
| hunk file, one CODE hunk, 0 relocations | 2 | `music` (58,668 B of code) and `gmusic` (59,732): the players with their samples (chapter 06) |
| raw code | 2 | `walt` (95,188, `jmp $106BC`), `rmenus` (103,232, `move.l #1234,$16D800`) — chapter 03 |
| other sizes, 26,136 to 132,810 | 72 | the stage files (`ariz`…`world3`, 3 of 132,554), the 1992 car files (`astra` 57,472 …), `rtimes`, `flags` (3,072), `weather` (3,840), the three `*skill` — data with no header, not read past their file lists |

The coverage table over the unpacked tree files the 59 screens (stride 40 measured on the head), the 2 hunk files, and leaves the 74 others OPAQUE; that is the honest figure and it is published as such.

## 2. The frames of 1994, which close by arithmetic and then by a picture

Fourteen files in seven pairs, 22,504,992 bytes, 89.73 % of the file bytes, and not a byte of header among them. The palette file of each pair is a whole number of **96-byte** entries, the frame file a whole number of frames, and the division leaves no remainder on 7 of 7:

| pair | frames | frame bytes | palette bytes | frames × 96 |
|---|---:|---:|---:|---:|
| `ast` (`VAUXHALL ASTRA GSI 16V`) | **139** | 22,528 | 13,344 | = |
| `cel` (`TOYOTA CELICA TURBO 4WD`) | 82 | 22,528 | 7,872 | = |
| `cli` (`RENAULT CLIO WILLIAMS`) | 83 | 22,528 | 7,968 | = |
| `cos` (`FORD ESCORT RS COSWORTH`) | 80 | 22,528 | 7,680 | = |
| `fia` (`FIAT CINQUECENTO TURBO`) | 82 | 22,528 | 7,872 | = |
| `min` (`MINI COOPER S`) | 117 | 22,528 | 11,232 | = |
| `usg` | **820** | 11,264 | 78,720 | = |

139 + 82 + 83 + 80 + 82 + 117 = **583** car frames; 583 × 22,528 + 820 × 11,264 = **22,370,304** bytes of frames and 1,403 × 96 = 134,688 of palette: 22,504,992. The car names are the six the menu program's table gives (chapter 06), matched to the file stems; the pairing is the arithmetic's, not the names'.

**The frame is not chunky, and that is decided before any render.** The palette is 32 entries of three bytes — `00 00 00 a4 29 00 b4 29 00 ac 29 00 5a 4a 41 10 10 10 ee 31 20 …` on `astpal.bin`, black then oranges, greys and a red, 8-bit values that are not multiples of 16 — so an 8-bit chunky pixel would be an index in 0..31, and **62 % to 73 % of the bytes in the six car files are above 31** (13,450 of 22,528 in `astdat`'s frame 0). They are bit patterns, and the frame is planar.

**The geometry was measured, not guessed.** None of the pre-briefing's candidates (176 × 128 × 8, 320 × 176 × 4, 352 × 128 × 4, 128 × 176 × 8) is right — every one assumes the frame has no padding — and the five layouts tried first (176 × 256 × 4 interleaved and contiguous, 352 × 128 × 2, 88 × 256 × 8, 176 × 128 × 8) rendered as streaks. What settled it:

1. the byte-equality rate at every lag 1..600 over the first frames of `astdat.bin` peaks at **30, 60, 90, 120 …** (88.1 %, 86.3 %, 85.0 % …, against 85.2 % at lag 1 and a floor of 30.6 %): the row is **30 bytes = 240 pixels**;
2. 22,528 = 30 × 750 + **28**: 750 rows of 30 bytes and 28 bytes over. 750 = 5 × 150. And 22,528 = **11 × 2,048**: a frame is eleven CD sectors, and the 28 bytes are the padding to the sector;
3. the row-pair equality with a 30-byte stride, over eight frames, dips to **0.0 % after row 300** — the boundary between plane 2 and plane 3 with 150-row planes (the other boundaries are at 100 % because the top rows of a car frame are black); no other plane count puts a boundary there;
4. 32 colours are 5 planes: 240 × 150 × 5 / 8 = 22,500.

**240 × 150 pixels, five contiguous bitplanes, one 32-colour RGB888 palette per frame.** `pdframes.py render _work/files/astdat.bin _work/files/astpal.bin 0` gave a red car seen head-on with a number plate, and frame 70 the same car turned; **both were sent to the owner, who confirmed them as the car they should be**. That is the closure this chapter rests on; the renders stay in `_work/render/`.

`usg` is the same layout at another size: stride **28 bytes = 224 pixels** (lags 28, 56, 84 … over the twenty fullest frames — the first frames are 97–100 % zero and measure nothing), 11,264 = 28 × 400 + 64 = 224 × 80 × 5 / 8 + 64. Rendered as 224 × 80 × 5 with its own palette per frame, frame 800 reads **`PRODUCTION`** under a gold emblem, with a ® mark, through a wipe that repeats the word three times down the frame; frames 100–700 are the emblem forming out of ripples and static. 820 frames of an intro — the file stem says whose. Twenty of the 820 palettes are all zero, in an alternating pattern over the first 32 frames (`cZcZ…`), which the renders take as "keep the previous palette"; the mechanism was not read from the code.

## 3. The six `.bit`, the six slots of `dendes.bin`, and the names of two studios

`denton3.bit` … `denton6.bit`, `fullneon.bit`, `offneon.bit`: 64,000 bytes each, all 256 byte values used, 64.8–65.2 % zero. The lag scan over `denton3.bit` peaks at **40** (66.3 %) and then, above all the row harmonics, at **8,000** (64.9 %): a 40-byte row and an 8,000-byte plane — **320 × 200 × 8 contiguous bitplanes**, 8 × 8,000 = 64,000, no palette in the file. Rendered with a grey ramp, `denton3.bit` and `fullneon.bit` read **`DENTON DESIGNS`** in large chrome letters over a starfield, `fullneon` the same with the letters lit; the other four are the same logo. **Denton Designs is on the disc only as pictures** — no string anywhere spells it — and the file stems (`denton`, `dendes`) are its abbreviation.

**And it is not the name the game signs with.** Running ([pc-powerdrive](https://github.com/vs-sr-dev/pc-powerdrive)), after the opening film it shows `POWERDRIVE`, `©1994 RAGE SOFTWARE LTD.`, `©1994 U.S. GOLD LTD.`, then the logos of U.S. Gold *&* **Rage Software**. The Denton Designs screens do not appear in the introduction; whether anything shows them was not established. This page gave Denton Designs as the studio until December 2026, from the files alone.

`dendes.bin`, 393,216 bytes = **6 × 65,536**: six 64 KiB slots, each a 64,000-byte 320 × 200 × 8 screen followed by 1,536 zero bytes. **Slot 0 is `offneon.bit` byte for byte, slot 1 is `fullneon.bit`** (SHA-1 equal); slots 2–5 are four more frames of the logo — slot 5 the logo behind static, 46.8 % zero against 64.8 % — matching none of the six `.bit`. So the disc carries the logo twelve times: six files and six slots, two of the twelve twice. The palettes of the 256-colour screens are not in these files; `rboot.bin` names all seven files at 0xD1B0 and its 1994 region is where a reader would look next.

## 4. The screens of 1992

The 59 files of exactly 51,200 bytes are 320 × 256 × 5 planes — 320 × 256 × 5 / 8 = 51,200 — and the coverage probe that files them measures the 40-byte stride on each head. Rendered grey, `credits` is a **photograph** of a group of people around a rally car (no text in the bitmap; whatever the credits say is drawn over it by the code, or is in the menu table), and `main` is a title screen; **the owner confirmed both as recognisable**. The fifty `f*` files, one to six per stage, are the backdrops named by the stage: `farizo2..6`, `faust2..6`, `fcors1,2,3,5,6`, `fdsrt1..5`, `ffinl1..6`, `fforest1..4`, `fgbr1..3`, `fmonte1..4`, `fsnow1,2,2a,2b,4,5`, and the six `fs*`. Their palettes are not in the files either.

## 5. What is chunky on this disc

Nothing. The 583 car frames are planar, the 820 intro frames are planar, the twelve logo screens are planar, the 59 backdrops are planar. A game whose art was drawn and rendered for the Amiga's bitplanes in 1992 and 1994 has no chunky buffer to convert, and chapter 03's zero on the C2P port is the same fact seen from the code.

## 6. The ZIP and the icon

`PD100295.ZIP` is read whole in chapter 04: PKWARE's format, two deflated members identical to two disc files. `trashcan.inf`, 1,172 bytes, begins `E3 10 00 01` — a Workbench `DiskObject`, version 1, the icon of a Trashcan drawer: the source tree was once a Workbench disk with a Trashcan, and the icon outlived the drawer. The seven-byte `s/startup-sequence` is plain text.
