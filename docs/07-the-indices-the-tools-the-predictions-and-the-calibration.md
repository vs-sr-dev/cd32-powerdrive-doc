# 07 — The indices, the tools, the predictions and the calibration: what the twentieth disc teaches the format, a toolbox of 796 with fifteen name collisions decided one by one, a coverage repair with controls, five hunches scored, and the fifty-first term

*Measure: `python tools/toolsdiff.py ../pc-celltosingularity-doc/tools` (notes/toolsdiff.txt); `python tools/dirguard.py --survey --timeout 20` (notes/dirguard-survey.txt); `python tools/<tool>.py --selftest` for every tool touched; `python tools/coverage.py selftest`; `python tools/rule0hook.py --report` (notes/rule0-report.txt); `python tools/pathcheck.py --needle …`; `python _work/calib3.py` (`claims wrong : 0 of 8` on arrival at 50 terms and again at 51); in the two index repositories, `python tools/addcolumn.py cd32-platform-notes.md tools/column-powerdrive.py`, `python tools/patch-powerdrive.py cd32-platform-notes.md`, `python tools/patch-powerdrive-readme.py README.md cd32-platform-notes.md`, and `python tools/patch-powerdrive.py README.md`.*

## 1. What the disc teaches the format, and where it went

Three denominators, each with its reason, before any of them is quoted: **19 repositories** (`cd32-*-doc`, this one included), **18 rows** in `cd32-gamelist-doc` before this session because Prey's CD32 and CDTV pressings share one repository — now 19 rows for 20 pressings — and **19 columns** in the platform notes' section 10, one per pressing, now 20. The Akiko table there said "of 17" beside a sentence claiming a recount against nineteen: stale by two, as the note beside it had warned it could be; it says "of 20" now, recounted against the list.

Pushed to **cd32-gamelist-doc** (branch `main`): the header's counts (19 repositories, 20 pressings, twenty columns), one row in *The discs* after James Pond 2, one paragraph in *The write-ups* in the form of the eighteen before it. The row's cells were measured by hand — Studio 28 characters, What-it-is 211, against the table's maxima of 38 and 216 the same way — because that repository has no `rowlen.py`; the measurement is in the patch script's docstring. Pushed to **cd32-platformnotes-doc** (branch `master` — the notes live on `master`, the gamelist on `main`, and this repository on `main`):

| where | what |
|---|---|
| intro | twenty discs; a paragraph on the twentieth |
| the disc list | the twentieth row |
| §2 | the `.TM` block identical on eighteen of the nineteen CD32-era discs (Speris carries `cdtv.device`; Prey CDTV has no banner) |
| §3 | *The fourth disc, and it answers the test — then adds a day*: the 15:1x prediction met, the volume cut at 15:14 indexing a 19:17 directory, the second day fourteen seconds after the first, and the seconds' parity as a new witness with the three neighbours' odd seconds beside it |
| §4 | the Akiko table recounted to **4 / 2 / 0 / 0 of 20**, the six `$C0DE0000` bitmap bytes named as the false positive, and *The fourth look*: the register-relative walk, its controls, and the instruction to run it on Dragonstone, Universe and Myth |
| §10 | the twentieth column, 33 rows, through `addcolumn.py` (33 new cells, none empty); "Twenty discs, and they bracket the format" |
| §11 | step 31 grows (walk from the load, not only match eight encodings); item 43: does the base date advance, and does the tree pass through FAT |
| README | the disc row above James Pond 2; "twenty columns" |

What the disc teaches, in one line each: a `.TM` copyright falsifies a PVD year for one `grep`, now on four discs; a stored-base clock can be proved from inside one image when the mastering stamps precede the file stamps; the seconds' parity separates a FAT tree from an Amiga one; a zero in the C2P column is only a zero after the register-relative walk; a preparer's company and a cruncher's author can be the same name on one disc and the rule about the field still holds; and a studio can be on a disc only as a picture.

## 2. The toolbox

**796 tools arrived**: the 619 of the PC line (`toolsdiff` against pc-celltosingularity-doc: common 619, differing **0**) plus 177 gathered from the nineteen CD32 repositories, the copy from the most recently committed repository winning. **Fifteen names existed in both lines with different bytes.** No CD32 tool in the box imports a colliding name (`grep -E "^(import|from) +(audio|budget|…)"` over the 796 finds five importers, all PC-line tools importing their own PC-line module; the four `importlib` users load `pp20.py`, `rnc.py` and the column modules by path), so the PC copies stayed in place and each parked CD32 copy was decided on what it is:

| name | PC copy (kept) | CD32 copy | decision |
|---|---|---|---|
| `ilbm.py` | EA IFF 85 / ILBM reader | ILBM + ANIM renderer to PNG | **brought in as `cd32ilbm.py`** |
| `planar.py` | headerless planar with a guessed geometry | Amiga planar renderer, interleaved/contiguous, HAM8, palettes | **`cd32planar.py`** — the renderer this session used; its unguarded `main()` was put under `if __name__ == "__main__"` so `_work/usgstrip.py` could import `read_planar` |
| `m68k.py` | CPS ROM byte-swap and reset vector | Capstone 68000 disassembly with raw hex | **`cd32m68k.py`** |
| `strdump.py` | printable runs | printable runs with per-hunk attribution | **`cd32strdump.py`** |
| `strs.py` | printable runs, names and paths | printable runs that strip `4E 75` (`rts` → `Nu`) and the other opcode digraphs | **`cd32strs.py`** — and the PC `strdump.py` showed why on its first run here: `Nu 9` in `rally` |
| `timeline.py` | every datable stamp, one list | directory stamps in write order with the gaps | **`cd32timeline.py`** (it wants `isodump.py`'s JSON; not run here) |
| `orphans.py` | things nothing can use | filename-shaped strings vs the directory, and the unnamed | **`cd32orphans.py`** |
| `audio.py` | Ogg/WAVE census | Prey's raw headerless audio | parked: Prey's |
| `budget.py` | where every byte goes | James Pond 2's sector budget with seven audio tracks | parked: JP2's |
| `census.py` | whole-tree census | Superfrog's file census | parked |
| `fnt.py` | Bianco Natale's `FONT8X12.FNT` | Liberation's `CHAR` font | parked |
| `lang.py` | which files hold Italian | Marvin's four language hunk files | parked |
| `pak.py` | Broken Sword 3's `data.pak` | Legends' `.Pak` decruncher | parked |
| `paths.py` | build-machine path leaks | HeroQuest II's `Legacy of Sorasil DISK n:` paths | parked |
| `sectormap.py` | who owns every sector | Microcosm's map against the declared size | parked |

Seven brought in, eight parked (in `_work/`, not committed). Three tools were written — `pdframes.py` (the seven pairs: census, probe, render, sheet), `pdmenus.py` (the five-pointer records), `svxinside.py` (8SVX by magic inside any file) — each with `dirguard.want_file`/`want_tree`, `nameguard.guard()`, selection by magic or arithmetic and not by extension, and a selftest that passes in a repository without the object and refuses a census of nothing. Two were grown: `akiko2.py` (`--follow`, `--base`, 22 checks) and `coverage.py` (seven probes and one pass, 269 → 288 checks). **806 `.py` in `tools/`** at the end: 796 + 7 + 3. Every selftest touched was run once with `PYTHONIOENCODING` unset (it was unset for the whole session): `coverage` 288/0, `akiko2` 22/0, `pdframes` 11/0, `pdmenus` 10/0, `svxinside` 7/0, `pathcheck` 10/0, `nameguard` 13/0, `dirguard` 13/0, `rule0hook` 28/0, `zipclocks` 12/0 with 8 skipped. The CD32 line's `rnc.py`, `hunkinfo.py`, `eightsvx.py`, `tmsector.py`, `pvd.py`, `tmblock.py`, `dis68k.py`, and the PC line's `iso9660.py` and `mode1.py`, have no selftest; they ran on the object and their outputs are in `notes/`. `m68kdis.py` still dies without arguments, as the pre-briefing said; `dis68k.py` was used instead.

**The survey**: `dirguard.py --survey` handed every one of 802 tools an empty directory as its only argument — the largest survey the guard has run, and the first over the CD32 line: **343 raised a traceback, 339 refused cleanly, 120 exited 0, 0 timed out**. The 343 are listed in notes/dirguard-survey.txt; most are readers of other objects that never expected a directory, and the number is a photograph, not a repair.

**The coverage repair**, with the controls that fail on the old code (notes/coverage-before.txt is the old code's table: 159 of 161 OPAQUE): `_rnc1` (magic, method, packed + 18 == length; a wrong length is OPAQUE), `_hunk` (`000003F3`, no resident names, table size 1..256, first 0, last n − 1, first hunk type CODE/DATA/BSS, and for one hunk 32 + 4 × size + 4 == length; a wrong length or a zero table is OPAQUE), `_iff85` (any four-letter printable form type, length + 8 == size; ILBM still files under `_ilbm`), `_diskobject` (`E3 10 00 01`; version 2 is OPAQUE), `_m68k_takeover` (`lea $DFF000,a6` then a DMACON/INTENA write within 64 bytes; the `lea` alone is OPAQUE), `_pd_screen320` (a length of 64,000 / 51,200 / 393,216 *and* a lag-40 equality peak measured on the 4,096-byte head; a blank head or a length of 64,001 is OPAQUE), and `pdframes_pass` (a `dat`/`pal` sibling pair whose arithmetic closes; a `dat` with no `pal` or a remainder stays OPAQUE). Nineteen new checks; the count of length-asking probes went from twenty-two to twenty-six and the check that counts them was updated to say so.

**Rule 0**: 203 shell calls through the hook at the moment the report was written for `notes/` (the commit and push that follow add a handful more, all allowed), 4 refused, 0 through. One refusal was the deliberate proof before the first tool; three were the habit firing — a `python -c "import capstone"` appended to a compound command, a `sed -i` on a scratch script, and a `python -c ""` left inside a long `cp` line — the same three forms the previous session's hook caught, and each was redone through a file. `python -` with nothing on stdin was not typed. Two arithmetic slips were caught by the program and not by eye: $2DB84 − $28000 was read as $DB84 for a quarter of an hour (it is $5B84, the third `lea $B80000,a5`), and the second CD driver's dispatch table was assumed at 216 + 14,752 (it is at $3B20, eight bytes on); both are in the notes as the wrong reading and the right one. **No absolute path** of this machine is in the documents, the tools or the notes (`pathcheck.py --needle` over the tracked files; `redactnotes.py --check` over `notes/`: clean).

## 3. The five hunches, scored

`_pre/question.txt` §P.7, unpriced, one line each:

**a.** *The frames are chunky 176 × 128 × 8, the `.bit` chunky 320 × 200 × 8, and the loader converts in software; the C2P port stays at 0 absolute and 0 relative once the `$38(a5)` candidates are followed to a table walker.* — **Half wrong, half right, and the wrong half was the headline.** Nothing is chunky: the frames are 240 × 150 × 5 planes with 28 bytes of padding (a candidate the brief did not list), the `.bit` are 320 × 200 × **8 planes**, and no converter exists. The C2P port is 0 in every form, and the three `$38(a5)` candidates are a table walker — an MFM sector encoder stepping by $440.

**b.** *`rboot.bin` holds a table of file names, reads through Akiko with its own directory walker like Myth's shim; `walt` is unpacked to a fixed address equal to its first `jmp`'s target; the RNC decoder in `rboot.bin` is ~300 bytes.* — **Right on the names and the driver** (26 names in `rboot.bin`, 153 in `rmenus`; a path lookup through a directory table, case-insensitive); **wrong on the address** (`walt` goes to $1000 and the `jmp $106BC` is its entry, $F6BC into the file); the decoder's size was not measured.

**c.** *The five-language table has 8-byte slots in 40-byte records, hundreds of records, English never empty and the others empty in tens.* — **Wrong on the model**: five absolute pointers per record, 121 records, one blank per language, and identity across languages as a shared pointer (40–48 of 121).

**d.** *The two music hunks are the same player with different sample sets, three 8SVX each at 8,000–11,000 Hz, under a minute; `credits.rnc` names a studio.* — **Right on the player, the rate and the length** (Oktalyzer, 8,363 Hz, 4.15 + 4.71 s of samples), **wrong on the count** (12 and 15), **wrong on the credits** (a photograph, no text) — and the studio was on the disc anyway, as twelve pictures.

**e.** *The ZIP's members are byte-identical to the disc's files; the second day is a second boot restoring the date; the platform notes get a fourth disc in §3, a second I²C user and a fourth drive-driver in §4, the twentieth column in §10.* — **Right on the ZIP** (two SHA-1s equal, and the record stamps equal the DOS stamps), **not testable on the mechanism** (two boots fourteen seconds apart is a byte; what restored the date is not), **done on the notes**.

Two right on their headline (**b**, **e**), one half (**a**), two wrong (**c**, **d**). The owner's question — chunky or planar, and who converts — was answered against the brief's headline hunch and in the owner's favour: the chip that names the console still converts nothing, and now it has been looked for where it could have hidden.

## 4. The calibration series

The series arrived at **fifty terms** with the previous session's **+5.00** appended, and `_work/calib3.py` checked the eight claims the previous repository made about it — 50 terms, sum 36.07, mean 0.7214, 27 negative, 1 zero, last ten 77.50 for a mean of 7.7500, tail run 0 — as `claims wrong : 0 of 8` before anything else was trusted.

This session's term is **+4.00**: the twelfth positive in a row, below Cell to Singularity's +5.00 because the brief's hunches missed more of what mattered — the geometry, the text model, the sample count, and the day of the first bulk write — while the object gave more than the brief foresaw. Appended by hand to `calib3.py` (the fourteenth session to do so; `--append` prints and does not write), with the eight claims updated: **51 terms, sum 40.07, mean 0.7857, 27 negative, 1 zero, last ten 76.50 for a mean of 7.6500, tail run 0**; the new term ranks 30 of 51 by absolute value. `claims wrong : 0 of 8` after the append.

**P20, P21 and P22 stay in declared pause**, as on the last thirteen objects: no family, no ancestor, no priced clauses.

## 5. What was left

The `rmenus` program past its load table and how it calls the driver; `walt` past its entry (the copper lists, the blitter, the AGA registers it touches — `agascan.py` was not run); how the CD driver builds its directory table from the disc (command 2 or 3); the RNC decoder's size at $5050; the players' pattern data; the palettes of the 256-colour logo screens and the 5-plane backdrops; the 72 stage and car data files of 1992; the twenty zero palettes of `usg`; what the NVRAM driver stores; the five language-name records that point at a `0xFF`. The decision was the prompt's — the boot to the first file loaded, the frames to a render, the text to the table — and it was kept, with these named as not done rather than not there.
