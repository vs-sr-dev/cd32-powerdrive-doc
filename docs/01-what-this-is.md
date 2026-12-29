# 01 — What this is: one MODE1 track of 38,133 sectors, 68 % of it zero, holding a 1992 rally game in 135 RNC files, six cars in 583 headerless frames dated 1994, a PC's ZIP, three clocks, and a loader that drives Akiko for the CD and the NVRAM and never for the graphics

*Measure: `python tools/mode1.py "<the .bin>" --census` (notes/mode1-census.txt); `python tools/mode1.py "<the .bin>" --cook _work/powerdrive.iso`; `python tools/iso9660.py _work/powerdrive.iso --vd | --tree | --gaps | --dates` (notes/iso-vd.txt, iso-tree.txt, iso-gaps.txt, iso-dates.txt); `python tools/iso9660.py _work/powerdrive.iso --extract _work/files`; `python tools/hashall.py _work/files` (notes/hashall.txt); `python tools/coverage.py tree --root _work/files` before and after the repair (notes/coverage-before.txt, notes/coverage-files.txt).*

## The object

A disc image in the form the owner keeps it: one `.bin` of **89,688,816 bytes** and a 103-byte `.cue` declaring one `MODE1/2352` track, `INDEX 01 00:00:00`, no audio track. 89,688,816 / 2,352 = **38,133.0 sectors exactly**. The `.bin`'s own modification time is 1996-12-24 — the dump, not the disc. The owner's framing was a title and a platform, *Power Drive* on the Amiga CD32, and the five languages in the file's name; the object's own words are in its primary volume descriptor:

```
system id      CDTV
volume id      PowerDrive
publisher      USGOLD
preparer       Rob Northen Computing, UK. Tel: + 44 428 707771 Fax: + 44 428 707772 - ISOCD 1.04 by Pantaray, Inc. USA -
creation       1992-12-21 15:14:49.00   (raw 1992122115144900)
```

and in a seven-byte file, `s/startup-sequence`: `rally`, a line feed, a line feed. That is the whole boot script.

Where the image sat on the owner's machine is not written here; the `.bin`, the `.cue` and everything extracted or rendered from them stay out of the repository (`.gitignore`), and the chapters cite the owner's confirmation of the two renders that were sent.

## The disc, in sectors

| what | sectors | bytes | share of the track |
|---|---:|---:|---:|
| raw track | **38,133** | 89,688,816 | 100 % |
| of which frame overhead (sync, header, EDC, ECC: 304 B/sector) | — | 11,592,432 | 12.93 % |
| user data (the cooked image) | 38,133 | 78,096,384 | — |
| declared volume (PVD volume space size) | **37,983** | 77,789,184 | — |
| past the declared volume | 150 | — | 148 zero + **2 malformed** (LBA 38131–38132) |
| user sectors entirely zero | **26,078** | 53,407,744 | **68.39 %** |
| the hole in front of the files (LBA 22..25621) | **25,600** | 52,428,800 | = **50.000000 MiB** |
| claimed by the file system (files + directories + descriptors) | 12,350 | — | — |
| unclaimed inside the volume | 25,783 | — | 2 runs: sector 21 × 25,601 (the `.TM` block then the hole) and 37951 × 182 |

The two malformed sectors are the tail of the dump and not of the master: LBA 38131 and 38132 fail EDC and both ECC parities, one carries mode byte 164 instead of 1 and a non-BCD MSF, and they sit past the declared volume behind 148 zero sectors. Every one of the other 38,131 has a correct sync, mode 1, a header equal to its LBA + 150, and a good EDC and ECC — 38,133 of 38,133 checked, not sampled.

The sum check: 16 (LBA 0–15) + 25,600 (the hole) + 180 (LBA 37951–38130) = 25,796 zero sectors in the three long runs, and 26,078 − 25,796 = **282 zero sectors inside files** in 259 single-sector runs — the black rows at the top of car frames (chapter 05). 12,350 + 25,783 = 38,133.

## The files

**161 files in one directory** (`s/`, holding the boot script) plus the root: **25,080,102 bytes**, 12,324 file sectors, **161 distinct SHA-1** (no file repeats another, and none crosses any of the 121 repositories beside this one: notes/crossall.txt). 25,080,102 / 77,789,184 = **32.24 %** of the declared volume.

| what | files | bytes | share of file bytes |
|---|---:|---:|---:|
| `*dat.bin` + `*pal.bin`, seven pairs: six cars and `usg` (chapter 05) | 14 | 22,504,992 | **89.73 %** |
| `.rnc` — RNC ProPack method 1, 135 of 135 closing on their CRC (chapter 05) | 135 | 1,626,621 | 6.49 % |
| `.bit` — six 320 × 200 × 8-plane screens of exactly 64,000 bytes | 6 | 384,000 | 1.53 % |
| `dendes.bin` — six 64 KiB slots holding six more such screens | 1 | 393,216 | 1.57 % |
| `rboot.bin` — raw 68000 code, no hunk header (chapter 03) | 1 | 99,510 | 0.40 % |
| `PD100295.ZIP` — PKZIP 2.0 from MS-DOS, two members (chapter 04) | 1 | 70,108 | 0.28 % |
| `trashcan.inf` — a Workbench icon, `DiskObject` magic `E3 10 00 01` | 1 | 1,172 | 0.00 % |
| `rally` — a hunk file, one CODE hunk of 440 bytes, zero relocations | 1 | 476 | 0.00 % |
| `s/startup-sequence` — `rally` | 1 | 7 | 0.00 % |
| **total** | **161** | **25,080,102** | **100 %** |

14 + 135 + 6 + 1 + 1 + 1 + 1 + 1 + 1 = 161; the bytes sum to 25,080,102 (`python _work/pct.py`, and notes/hashall.txt's third column).

## The four denominators

Every figure in these documents names one of these:

1. **38,133 raw sectors** (89,688,816 bytes) — the track; **37,983** when the sentence is about the declared volume.
2. **161 files** (25,080,102 bytes) — the file system.
3. **135 RNC files** (1,626,621 packed → **8,533,036** unpacked, × 5.246) — the 1992 game.
4. **the code**: `rally` 440 bytes, `rboot.bin` 99,510, `rmenus` 103,232 unpacked, `walt` 95,188 unpacked, and the two music players, 58,668 and 59,732 bytes of CODE hunk — 298,370 bytes of program, of which the two loaders and the two programs are what chapter 03 reads.

Where a chapter samples instead of counting it says how many of how many. The censuses here are the 38,133 sectors, the 161 files, the 135 RNC files, the 14 frame files (1,403 frames), the 121 records of the five-language table, and the 27 samples in the two players.

## Coverage, before and after

`coverage.py` — the PC line's classifier, 619 tools common with the previous object and 0 differing — arrived with no probe for RNC, for an AmigaDOS hunk file, for an IFF form other than ILBM, for a Workbench icon, for raw 68000 code, or for a headerless planar frame. Over the 161 extracted files it filed **159 of 161 as OPAQUE (99.72 % of the bytes)** and closed at residue 0, which is the defect the collection has met before: a table that adds up says nothing about what it recognised.

| | specified | decoded | derived | opaque |
|---|---:|---:|---:|---:|
| before (notes/coverage-before.txt) | 2 files, 70,115 B | 0 | 0 | **159 files, 25,009,987 B** |
| after (notes/coverage-files.txt) | 4 files, 71,763 B | **135 files, 1,626,621 B** | **22 files, 23,381,718 B** | **0** |

The repair is seven probes and one pass, each with a control that would fail on the old code (chapter 07): RNC method 1 whose packed length closes on the file (DECODED — Rob Northen's, unpublished, read by third parties); AmigaDOS hunk with the table arithmetic (SPECIFIED); EA IFF 85 of any form type with the length closing (SPECIFIED; no disc file is one, the 27 8SVX inside the players are); `DiskObject` (SPECIFIED); `lea $DFF000,a6` followed by a DMACON or INTENA write (DERIVED: a shape, not a format); a 320-pixel planar screen whose row stride of 40 bytes is *measured on the head* and whose length is one of the three this disc has (DERIVED); and a pair pass that files a `*dat.bin` with a sibling `*pal.bin` whose arithmetic closes (DERIVED, because the geometry was read out of the bytes and a rendered frame was recognised by the owner). Over the 135 unpacked files the same table files 59 as 320 × 256 × 5 screens and the two players as hunk files and leaves **74 OPAQUE** — the stage and car data files and the two raw programs, which have no magic and whose layouts were not read past their file lists (notes/coverage-unpacked.txt).

## What the owner said, and what the object says

The owner said a title, a console and five languages. The five languages are bytes — a 121-record table with five pointers per record (chapter 06). The title is bytes only in the volume identifier, `PowerDrive`. The object adds: `USGOLD` as publisher; Rob Northen Computing as preparer with ISOCD 1.04, the same string Myth carries in upper case; a Commodore trademark block at sector 21 copyright **1993**, which falsifies the PVD's 1992; **three clocks** in one directory (chapter 04); a 50-MiB hole in the same place Myth has one; a PKZIP 2.0 archive whose two members are byte-identical to two files beside it; a boot chain of four programs that ends in code loaded at address $1000; a multi-device I/O library with a floppy MFM encoder and an `RDSK` parser aboard a CD-only console; **Denton Designs**, written nowhere as text and rendered as a 320 × 200 logo in six screens, while the game signs itself Rage Software (chapter 05); the six cars by their full names — `MINI COOPER S`, `FIAT CINQUECENTO TURBO`, `RENAULT CLIO WILLIAMS`, `VAUXHALL ASTRA GSI 16V`, `FORD ESCORT RS COSWORTH`, `TOYOTA CELICA TURBO 4WD` — with their prices; and 27 Oktalyzer samples named after `.WAV` files from a PC.

What the object does not say: the year it was sold, who wrote what, whether a floppy release existed. The Year cell in the indices is argued from the clocks in chapter 04 and is a range.
