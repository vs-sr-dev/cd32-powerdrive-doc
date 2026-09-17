# 03 — The boot chain and Akiko: a seven-byte script, a 440-byte hunk that reads the same file twice, a loader that copies itself to $28000 and carries four device drivers for a console with one drive, and the chip that drives the CD and the NVRAM through a base register — and does not convert a single pixel

*Measure: `cat _work/files/s/startup-sequence`; `python tools/hunkinfo.py _work/files/rally` (notes/hunk-rally.txt); `python tools/dis68k.py _work/files/rally 32 440 --base 0`; `python tools/dis68k.py _work/files/rboot.bin 0 600 --base 0`, `… 0x12AA 260`, `… 0x13A2 200`, `… 0x6AE 220`; `python tools/cd32strs.py _work/files/rboot.bin --min 5`; `python tools/akiko2.py _work/files/rboot.bin _work/files/rally` and `… _work/unpacked/*.unp` (notes/akiko2-programs.txt, akiko2-unpacked.txt); `python tools/akiko2.py --follow --base 0x28000 _work/files/rboot.bin` (notes/akiko2-follow-rboot-base.txt); `python _work/dispatch16.py` (notes/dispatch16.txt); `python tools/akiko.py _work/powerdrive.iso`, `python _work/findc0de.py` (notes/akiko-iso.txt, c0de-hits.txt).*

The offset convention, fixed before any address is quoted: `rally`'s code is a hunk whose data starts at file offset 32, so a hunk offset is the file offset minus 32; `rboot.bin` is raw and its file offset *is* its offset, and once it has copied itself its address is **$28000 + offset**; `rmenus` unpacked is raw at **$155000 + offset**; `walt` unpacked is raw at **$1000 + offset**. Instruction bytes are quoted from `dis68k.py`, whose byte column is the authority (its Capstone operand text is not trusted for immediates).

## 1. `s/startup-sequence` → `rally`: dos.library, twice

The script is `rally`, a line feed, a line feed — seven bytes. `rally` is an AmigaDOS hunk file of one CODE hunk, 110 longwords, zero relocations. Read whole (hunk offsets):

| hunk offset | bytes | what |
|---|---|---|
| +00 | `7e 1f 41 f9 00 df f1 80 42 58 51 cf ff fc` | `moveq #$1f,d7; lea $DFF180,a0; clr.w (a0)+; dbra` — the 32 colour registers to black |
| +0E | `33 fc 01 00 00 df f0 96` | `move.w #$0100,DMACON` — clear bit 8, **bitplane DMA off**: the screen goes dark |
| +16 | `2c 79 00 00 00 04 72 02 20 3c 00 01 a0 00 4e ae ff 3a` | `AllocMem($1A000 = 106,496, MEMF_CHIP)` |
| +2E | `61 00 01 00 6b cc` | `bsr L04; bmi L00` — a test on the block, retry from the top if it fails |
| +34 … +52 | | the pointer stored at +18A; a **second** `AllocMem($1A000, MEMF_CHIP)` stored at +186, untested |
| +58 … +6C | | `OpenLibrary("dos.library", 0)` (−$228), base at +192 |
| +74 … +A6 | | `Open("rboot.bin", 1005)` (−$1E), `Read(fh, block 1, $1A000)` (−$2A), `Close` (−$24) |
| +BA … +FC | | `Open("rboot.bin", 1005)`, `Read(fh, block 2, $1A000)`, `Close` — **the same file, a second time, into the second block** |
| +100 | `2c 79 00 00 00 04 4e ae ff 6a` | `SuperState()` (−$96) |
| +10A … +126 | | 50 frames counted on `VPOSR` (wait for the beam below line 10, then above 11, `dbra` with d7 = $31) |
| +12A | `20 7a 00 5e 4e d0` | `movea.l block1,a0; jmp (a0)` |
| +130 (L04) | `0c 80 00 04 20 00 … 06 81 00 01 a0 00 0c 81 00 02 80 00` | the test: **reject the block unless it lies wholly below $28000 or wholly at or above $42000** |
| +15E … +184 | | four halt loops that paint COLOR00 yellow, red, green or blue and spin |
| +196 … +1B4 | `dos.library`, `rboot.bin`, `rboot.bin` | the three strings; the last six bytes are `00 28` + `HUNK_END` |

Two things the pre-briefing had not read. The second file name at +1B4 is **`rboot.bin` again**: the 99,510-byte loader is read twice into two chip blocks, and only the first is jumped to. And the constraint on the first block — not overlapping **$28000–$41FFF**, a window of exactly $1A000 = 106,496 bytes — is explained by the loader's first instructions: it copies itself to $28000 with a forward byte loop, and a source overlapping its destination would eat itself. The second, unconstrained copy is read and never used by the path that runs; there is a backward-copy loop at `rboot.bin` offset 0x40 that is never reached either. Neither is a defect; they are a loader written to survive whichever block the OS hands it. The colour of the halt tells which step failed: yellow (`$FF0`) no memory, red (`$F00`) no dos.library, green (`$0F0`) no file, blue (`$00F`) a short read.

## 2. `rboot.bin`: a machine take-over, a self-copy, and a library of four devices

```
0000  4d f9 00 df f0 00        lea $DFF000,a6
0006  3d 7c 03 f0 00 96        move.w #$03F0,DMACON     all DMA channels but audio off
000c  3d 7c 3f ff 00 9a        move.w #$3FFF,INTENA     every interrupt off
0012  13 fc 00 17 00 bf ed 01  move.b #$17,$BFED01      CIA-B ICR: all sources cleared
001a  3d 7c 3f ff 00 9c        move.w #$3FFF,INTREQ
0020  61 00 00 2e              bsr $50                  d7 = $80000; the fast-RAM probe behind it is dead code (bra over it)
0024  43 fa ff da              lea 0(pc),a1             own start
0028  2c 3c 00 01 a0 00        move.l #$1A000,d6
002e  20 7c 00 02 80 00        movea.l #$28000,a0
0034  10 d9 53 86 66 fa        move.b (a1)+,(a0)+ ; subq.l #1,d6 ; bne      106,496 bytes copied
003a  4e f9 00 02 80 88        jmp $28088               = offset $88 of the copy
0088  4e f9 00 02 92 aa        jmp $292AA               = offset $12AA
```

The OS is never called again: `rally`'s `SuperState()` and these five stores are the last the machine hears of Exec. What follows at $12AA is the loader's main line:

```
12aa  lea $120000,a5 ; lea $280CA,a6 ; move.l #$11FC,d7 ; move.b (a6)+,(a5)+ ; dbra
        -> the CD driver, offsets $CA..$12C6 (4,604 bytes), copied to $120000
12c2  lea $403B2,a7                            a stack
12ce  jsr $29418                               vectors: level 2 -> $2928C, level 3 -> $29990; CIA-A/B set up
12d4  d0=3, a2=$130000, jsr $2DB84 until d0=0  drive command 3
12ea  d0=2, a2=$130000, jsr $2DB84 until d0=0  drive command 2
1300  d0=5, a0=$35940 ("gmusic.rnc"), a1=$178800, a2=$130000, jsr $2DB84 until d0=0
1322  d0=5, a0=$35936 ("music.rnc"),  a1=$178800, …
1344  a0=a1=$178800, d0=0, bsr $5050           unpack in place (the RNC decoder sits after NVIOEND)
1356  d0=6, d1=0, jsr $2D3EC                   the music player
1360  clr.w BPLCON1, BPLCON2, FMODE ($DFF1FC — an AGA register: the loader assumes AGA)
13a2  cmp.l #$1F3800,$35DEA ; beq              a probe result compared with 2,046,976
13b8  d0=5, a0=$3592A ("rmenus.rnc"), a1=$155000, a2=$130000, jsr $2DB84 until d0=0
13da  a0=a1=$155000, d0=0, bsr $5050           unpack in place
13f6  jmp $155000                              -> rmenus
```

**The first file the loader opens is `gmusic.rnc`, then `music.rnc`, both to $178800; the first program it hands control to is `rmenus.rnc` at $155000.** `$2DB84` is offset $5B84: `lea $B80000,a5; lea $DFF000,a6; jsr $280CA` — the entry to the CD driver at offset $CA with d0 the command and a5 the Akiko base. That driver dispatches d0 < 16 through a table of sixteen word offsets at $188 (`lea $188(pc),a3; add.w d0,d0; adda.w (a3,d0.w),a3; jsr (a3)`): commands 2 and 3 write a command byte into the driver's variable block (`move.b #2,$3C(a6)` → a transmit routine); **command 5 is "load a file by path"** — its handler at $6AE splits the path on `/` or `\`, walks a directory table in memory whose records are *name length, a longword, a parent index, the name*, compares **case-insensitively** through a to-upper routine, and returns the extent to a sector reader. No `CD001`, no root-extent constant and no path-table LBA occur in the file: the table is built by the driver from the disc at an earlier command, and how it is built was not read (chapter 07, what was left).

What else `rboot.bin` carries, by the labels its own author left at the ends of the modules:

| label | offset | what precedes it |
|---|---|---|
| `CDIOEND` | 0x127C | the Akiko CD driver: a5-relative, 16 commands, 46 register accesses walked |
| `DOSIO` | 0x2AD6 | a filesystem layer with allocation bitmaps (`bset`/`bclr` on a table, `ori.b #$80,(a0)` as a dirty flag) and **BSTR volume names of at most 30 characters** — AmigaDOS conventions |
| `FDIOEND` | 0x332C | a **floppy driver with an MFM sector encoder**: a5 steps through a table in $440-byte (1,088) units, writes `$44894489` — the Amiga MFM sync — and addresses `$38(a5)`, the data checksum of an MFM sector, and `$40(a5)`, its data |
| `RDSK` / `PART` | 0x3478 / 0x34F4 | a **hard-disk driver that parses a RigidDiskBlock** and its partition list |
| `HDIOEND` | 0x3A6C | its end |
| `CDIOEND` | 0x4BBC | **a second assembly of the CD driver** — same dispatcher (`47 fa … d0 40 d6 f3 00 00 4e 93` at 0x3AE0 with its table at 0x3B20), same registers, 45 accesses; 5,428 of the first 6,000 bytes differ from the first copy, so it is the same source assembled at another origin, not a byte copy |
| `NVIOEND` | 0x5048 | the **NVRAM driver**: a2 = `$B80030`, 34 accesses to the I²C port |
| (the decoder) | 0x5050 | the in-place unpacker the main line calls with a0 = a1 |
| file names | 0xD1B0–0xD2B3, 0xD92A–0xD95F | `astdat.bin … usgpal.bin`, `dendes.bin`, the six `.bit`; `rmenus.rnc`, `music.rnc`, `gmusic.rnc`, `music.rnc`, `fiat.rnc` |

This is Myth's shim, grown: the platform notes record Myth's 18,656-byte loader as "four media back ends — DOS, floppy with MFM decoding, hard disk with `RigidDiskBlock` parsing, and CD driven straight through Akiko", by the same preparer. Power Drive's is 99,510 bytes with the CD driver twice, a floppy *encoder* as well as a decoder, an RDB parser, and an NVRAM driver Myth did not need — on a console with one CD drive, no floppy and no hard disk. Which of the four is used is decided by the code that runs: the main line calls only the CD path. The other three are the library's, not the disc's.

## 3. `rmenus` at $155000, `walt` at $1000

`rmenus` unpacked begins `23 fc 00 00 04 d2 00 16 d8 00` — `move.l #1234,$16D800` — then sets a7 to `$16DBE8` and writes into `$155300`: every address it touches lies inside $155000 + 103,232, which is how a raw file with no relocation says where it lives. Its load table is at offset 0xBDBA: twelve-byte records of *name pointer, work buffer ($1607E0, inside its own image), destination* — `walt.rnc` → **$1000**, `mini.rnc`, `fiat.rnc`, `clio.rnc`, `astra.rnc`, `cossie.rnc`, `celica.rnc` → **$110000**, `comp1.rnc` and `sarea2.rnc` → $198800. `walt` unpacked begins `4e f9 00 01 06 bc` — `jmp $106BC` — and $106BC − $1000 = **file offset $F6BC**, where the code reads `lea $DFF000,a6; move.w #$3FFF,INTENA; move.w #$3FFF,INTREQ; move.w #$07F0,DMACON; clear 16 colours; move.w #$8240,DMACON; move.l #$1889B0,$10E30` — an entry, with its variable at $10E30 = offset $FE30 inside the 95,188-byte image. At offset $6BC, the other reading, the bytes are `ff ff ff d2 2f ff` — data. So the load address is $1000 and the entry is $106BC, and the pre-briefing's "the jmp's target says the load address" was wrong by $F6BC: it says the entry, and the load table says the address.

`rmenus` names **153 files** in two lists (132 `.rnc`, with `fgbr1.rnc` twice, at 0xC1FA–0xC754, and the 21 files of 1994 at 0x1454E–0x14630, the same list `rboot.bin` carries at 0xD1B0); `walt` names **none**. Every file the game loads is loaded by `rmenus` through the driver in `rboot.bin`; `walt` is the engine, and the menu program is the dispatcher. Not read: how `rmenus` calls the driver (it does not `jsr $2DB84` by that constant; the entry it uses was not traced), and `walt` past its entry.

## 4. Akiko, three columns and a fourth look

The platform notes keep Akiko as three columns because the chip does three unrelated jobs: the CD-ROM interface, the I²C port to the 1 KB serial EEPROM, and chunky-to-planar conversion. The absolute scan (`akiko2.py`, all eight address registers, `lea` and `movea.l` forms) over `rboot.bin`, `rally` and the 135 unpacked files:

| column | `rboot.bin` | `rally` | 135 unpacked | the whole image |
|---|---|---|---|---|
| `$00B80000` pointer load — the drive | **3** (a5 at 216, 14968, 23428) | 0 | 0 | 3 |
| `$00B80030` — the I²C port | **2** (a2 at 19984, 20100) | 0 | 0 | (not counted by `akiko.py`, which counts `$B80000` only) |
| `$00B80038` / `$3C` — the C2P port, as an operand | **0** | 0 | 0 | 0 |
| `$C0DE0000` — the identification constant | 0 | 0 | 0 | **6, all inside `*dat.bin`** |
| bare `00 B8 00 xx` (context) | 6 | — | 565 | 303 |

The six `$C0DE0000` are the false positive this table has to name: at file offsets 56,743,128 (`celdat.bin`), 60,409,446 (`cosdat.bin`), 65,911,901 (`mindat.bin`) and three in `usgdat.bin`, every one between runs of `ff` and `00` — `ff ff ff ff c0 de 00 00 1f ff` — in files that chapter 05 shows to be 5-plane bitmaps. Four bytes of a bitplane that happen to spell the constant, at odd offsets as often as even.

**The fourth look is the one the owner asked for.** Once a driver has done `lea $B80000,a5`, the C2P port is `$38(a5)` — a displacement, and no scan for the bytes `00 B8 00 38` will ever see it. Three discs in the collection drive the CD through such a base (Dragonstone, Universe, Myth), and the absolute scan would have called a `move.l d0,$38(a5)` on any of them a negative. `akiko2.py --follow` was written for this: from every Akiko load the byte scan finds it **walks the code** — linear flow, the targets of `bsr`/`Bcc`/`DBcc`/`bra` and of `jsr d16(pc)`, and with `--base 0x28000` the `jsr abs.l` targets inside the loaded image — until `rts`, an indirect jump, or the first instruction that writes the base register (a `lea d16(a5),a5` table step, a `movem.l (a7)+` restore), and reports every `(An)`/`d16(An)`/`d8(An,Xn)` access on the way as the absolute Akiko register it touches. Its selftest carries the controls that decide whether its word is worth anything: the positive control (`lea $B80000,a5; move.l d0,$38(a5)` must be found), the subroutine control (the access in a `bsr` target placed *after* the caller's `rts` must be found — this is the shape of Power Drive's driver, and a linear sweep misses it), the table-walker control (after `lea $440(a5),a5` it must not be attributed), the restore control, and the unreachable control. 22 checks.

On `rboot.bin`:

| load | walked | registers reached (Akiko offset) | paths ended |
|---|---:|---|---|
| a5 = `$B80000` at 216 | **46** | `$04` ×6, `$08` ×11, `$10` ×2, `$14` ×2, `$18`, `$19` ×2, `$1A` ×4, `$1D` ×3, `$1F` ×6, `$20` ×4, `$24` ×5 | 30 `rts`, 2 rewrites, **1 `jsr (a3)`** |
| a5 = `$B80000` at 14968 | **45** | the same eleven | the same |
| a2 = `$B80030` at 19984 / 20100 | **21 / 13** | `$30` only | 6 `rts`, 1 rewrite |
| a5 = `$B80000` at 23428 | 0 | — | it is the `jsr $280CA` caller; the walk enters the driver and stops at its own reload of a5 |

The one `jsr (a3)` per driver is the sixteen-way dispatcher, closed by hand in `_work/dispatch16.py`: sixteen handlers from the table at $188 and sixteen from the table at $3B20, walked with a5 = `$B80000`, reach `$04 $08 $10 $14 $18 $19 $1A $1D $1F $20 $24` and nothing else — **C2P through an Akiko base: 0, in 32 handlers**. The eleven registers are the same eleven the platform notes list for Myth's driver, which is the same author's driver.

And the 94 `$38`/`$3C` displacements on *any* register, listed by the linear sweep so that a reader can close each one: **80 on a6**, which in every case is `lea d16(pc),a6` — the driver's variable block, where `$3C(a6)` is the command byte and `$38(a6)` a longword of status; **4 on a5**, three of them `lea $38(a5),a0` at 11824, 12126, 12152 inside the MFM encoder (a5 = `$C(a6)` + $400, stepping by $440: a floppy sector, whose byte $38 is the data checksum) and one `divu.w $38(a5,d2.l)` at 82724 in the 1994 data region; and 10 indexed forms on a0, a1, a4, a7 in bytes that are not code. In `walt`: 2 candidates, both indexed forms in data; in the two players: 43 and 11, all inside the 8SVX bodies. None is Akiko.

**So the C2P column stays at zero on the twentieth disc, and for the first time the zero has been checked in the form that could have hidden a positive.** The question the owner has asked of twenty discs — does anything convert chunky to planar, and with what — closes from the other side in chapter 05: nothing on the disc is chunky. The 583 car frames are five contiguous bitplanes of 240 × 150 with a 32-colour palette per frame; the six `.bit` and the six slots of `dendes.bin` are eight contiguous bitplanes of 320 × 200; the 59 backdrops are five planes of 320 × 256. There is nothing to convert, so nothing converts, and the chip that names the console reads its disc and its 1 KB of save memory and is otherwise unused — as on the nineteen before it.

## 5. What the drive-driver tells the platform notes

The third-party map of Akiko's CD registers, read against the driver's accesses: `$04` and `$08` the interrupt request and enable longwords (read-modify-write, `and.l $4(a5),d0`, `move.l $8(a5),d0`); `$10` and `$14` the DMA and command/response buffer addresses (`move.l $10(a5),$5c(a6)` saves them, `move.l a2,$10(a5)` sets them from the $130000 work buffer the main line passes in a2); `$18` the subcode index, cleared; `$19`/`$1A` the transmit and receive indices; `$1D`/`$1F` the transmit and receive completion bytes; `$20` the DMA sector index, cleared with `clr.w`; `$24` the configuration longword, masked with `#$FBFFFFFF` and or-ed with `#$79000000` after the mode bit is read. This is the fourth disc driving the drive directly (Dragonstone, Universe, Myth, Power Drive: **4 of 20**), the second using the I²C port (Universe, Power Drive: **2 of 20**), the twentieth with the C2P port untouched (**0 of 20**) and the twentieth with no `$C0DE0000` as code (**0 of 20**, the six bitmap hits named). And the mechanism the notes ask to condition on holds again: a loader that clears `INTENA` and `DMACON` in its first six instructions and opens no device has no other way to the disc or to its save memory.
