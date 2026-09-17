# 04 — The clocks: the fourth disc stamped 21 December 1992, a volume mastered at 15:14 that holds a file written at 19:17 the same day, a second day that starts fourteen seconds after the first, 161 of 162 records with an even second, and a ZIP whose two members carry the disc's own dates

*Measure: `python tools/iso9660.py _work/powerdrive.iso --vd` and `--dates` (notes/iso-vd.txt, iso-dates.txt); `grep "^/" notes/iso-tree.txt | awk '{print $4" "$5"  "$1"  "$2"  LBA "$3}' | sort` (notes/writeorder.txt); `awk '{split($2,t,":"); s=t[3]+0; if (s%2) odd++; else even++} END{print even, odd}' notes/writeorder.txt`; `python tools/zipdir.py _work/files/PD100295.ZIP`, `python tools/zipclocks.py …` (notes/zipdir.txt, zipclocks.txt); `unzip` into `_work/zipout` and `sha1sum` against `_work/files/rmenus.rnc` and `walt.rnc`; `python tools/tmsector.py _work/powerdrive.iso` (notes/tm-banner.txt).*

## 1. Three clocks in one directory

The 161 file records and the one directory record, by day, from the seven raw bytes of every record (`--dates` prints them; 109 distinct stamps over 162 records, all valid):

| day | records | first … last | what |
|---|---:|---|---|
| 1984-02-01 | 2 | 13:29:36 `rally`, 13:29:48 `rboot.bin` | the two boot programs, twelve seconds apart |
| 1984-02-10 | 1 | 11:50:46 `rmenus.rnc` | the menu program — the same stamp the ZIP carries for its `RMENUS.RNC` |
| **1992-12-21** | **53** + `s/` | 15:08:24 `fin3.rnc` … 19:17:20 `s/` | the ZIP at 15:12:01, the root at 15:12:16, the PVD at 15:14:49, then the `f*` backdrops 15:19:00–15:19:40 (49 files), `astpal.bin` 16:05:14, `walt.rnc` 17:32:22 |
| **1992-12-22** | **92** | 15:08:38 `dendes.bin` … 15:53:26 `fullneon.bit` | the stages, cars, menus, music: 15:17:36–15:31:52 in three bursts, then the six `.bit` at 15:52:10–15:53:26 |
| 1994-12-07 | 10 | 13:23:32 `minpal.bin` … 16:00:22 `cosdat.bin` | five car pairs, palette before frames on every pair, 40–80 s apart |
| 1994-12-10 | 2 | 11:20:44 `usgpal.bin`, 11:39:58 `usgdat.bin` | the intro |
| 1994-12-15 | 1 | 13:26:54 `astdat.bin` | the sixth car's frames; its palette is the one dated 1992 |
| 1996-12-24 | — | the `.bin`'s own mtime | the dump |
| **1993** | — | the `.TM` block at sector 21: `Copyright (c) 1993 - Commodore Electronics Ltd.` | the one date on the disc that is a year and not a stamp |

2 + 1 + 53 + 92 + 10 + 2 + 1 = 161. The 1994 clock behaves like a clock: five pairs on one afternoon, each palette written a minute before its frames, three days of work over nine days, and the newest file on the disc, `astdat.bin`, at 1994-12-15 13:26:54. Nothing on the disc contradicts December 1994 as when the car frames were made. The 1984 clock is three files eleven years and ten months behind them, and it is the same on the disc and inside the ZIP (below). The 1992 clock is the one the collection already knows.

## 2. The fourth disc of 21 December 1992 — and what the fourth one adds

The platform notes (section 3) hold three discs with an afternoon of 1992-12-21 in their records — Banshee's 41 files at 15:11:46–15:27:34, Marvin's PVD at 15:15:40, Myth's bulk write at 15:12:38–15:15:31 — three publishers, three studios, one quarter hour, and the written prediction for the fourth: *look for the first bulk write near 15:1x and let the rest of the session run where it likes*. Power Drive is the fourth, and it is the same preparer as Myth (Rob Northen Computing, ISOCD 1.04, the same 50-MiB hole at the same LBA), so it is the first of the four that shares a mastering house with another.

What it shows, in the order the stamps put it:

| 1992-12-21 | stamp | witness |
|---|---|---|
| first record of the day | 15:08:24 | `fin3.rnc` — a single stage file, before everything |
| the ZIP | **15:12:01** | `PD100295.ZIP`, the one record on the disc with an odd second |
| the root directory record | **15:12:16** | fifteen seconds after the ZIP |
| the PVD's creation date | **15:14:49** | 2 m 33 s after the root record |
| the first bulk write | **15:19:00–15:19:40** | 49 `f*` backdrops in forty seconds — **inside the 15:1x window the note asked for**, and *after* the PVD |
| `astpal.bin` | 16:05:14 | a 1994 car's palette, dated 1992 |
| `walt.rnc` | 17:32:22 | the game engine |
| `s/` | 19:17:20 | the boot script's directory — the last write of the day |

**A volume whose PVD says it was created at 15:14:49 contains a directory whose record says 19:17:20 the same day, and a file at 17:32:22.** Under one clock that is impossible: a master cannot index a file that will be written four hours later. So the stamps are not one clock's. The reading the notes proposed — a machine with no battery clock, restoring a stored date at every boot and running forward from it — fits every line: the mastering session booted, ran ~12 minutes, and cut the volume at "15:14:49"; the session that wrote the backdrops booted and ran ~19 minutes; the one that wrote `walt` and `s/` ran past "19:17"; and "15:08:24" is a boot plus eight minutes of some other day. The time of day is uptime, and the date is the stored base. The prediction — a clustered start — is met by the mastering stamps (15:12–15:14) and by the first bulk write (15:19); everything else runs where it likes, as the note said it would.

**What the note did not predict is the second day.** 92 files are stamped 1992-12-22, from 15:08:38 to 15:53:26, and their first stamp is **fourteen seconds** after the first stamp of 1992-12-21 (15:08:24). Two days that both begin at 15:08 are not two calendar days: they are two boots of the same machine, with the day advanced by one between them. A fixed stored base does not advance; a base that is *rewritten* does — a startup that restores the date from the boot volume (a file, or the newest file on it) after a session that left something dated the next day would start the next boot one day on, at the same time of day. Which mechanism it was is not in the bytes; that the two days are two boots fourteen seconds apart in uptime is. Section 3 of the platform notes gets that observation as the fourth disc's line, and the second day as the new test: *on the fifth, look for whether the days advance*.

## 3. The seconds, which are a witness nobody had asked for

Every record's second, from the raw byte: **161 of 162 are even**. The one odd second is the ZIP's, 15:12:01. The PVD's 15:14:49 is odd too. An AmigaDOS datestamp holds ticks of 1/50 s and has no reason to prefer even seconds; an MS-DOS/FAT timestamp holds **two-second** resolution and cannot hold an odd one. So 161 of the 162 directory records were stamped by a FAT file system — or by files whose stamps passed through one — and one record, plus the PVD, by the Amiga's own clock on the mastering machine. The ZIP was written to the source tree by the Amiga at 15:12:01 and the volume was cut fifteen seconds and two and a half minutes later; everything else on the disc arrived with FAT stamps.

That relocates the stuck clock. The stuck-at-1992 clock is on the machine that stamped the *files* — the PC-side or FAT-side tree the source was built on — and the Amiga that ran ISOCD had the same afternoon, because the PVD and the root record say 15:12–15:14 too. Two clocks agreeing on a false afternoon is one more thing the fixed-base hypothesis has to explain, unless the FAT stamps were themselves copied from Amiga stamps by a transfer that keeps mtimes (in which case the 2-second rounding is the transfer's, and the clock is still the Amiga's). The bytes do not choose between these; they say only that the rounding happened. And it is this disc's rounding, not the afternoon's: the 1992-12-21 stamps the three neighbours' own `docs/` quote have odd seconds freely — Banshee 25 even against 16 odd, Marvin 6 against 4, Myth's `15:12:38`, `15:13:51`, `15:15:29`, `15:15:31`, `17:10:58` (`grep -rhoE` over their `docs/`, distinct values; their full record lists were not re-read). So the FAT hop is Power Drive's — a source tree that came through a PC — and the shared afternoon is something else, on machines that stamp odd seconds. The platform notes get both: the parity test as a step, and the fact that on the fourth disc it separates the file clock from the mastering clock.

## 4. The ZIP

`PD100295.ZIP`, 70,108 bytes: PKZIP 2.0, host MS-DOS (version-made-by `0x0014`), two members, deflate, 70,343 → 69,898 (RNC data does not deflate: 0.63 % saved), no extra fields, no comment. Its members and their DOS stamps:

| member | DOS stamp | on the disc | disc record stamp | SHA-1 |
|---|---|---|---|---|
| `RMENUS.RNC` 37,637 B | **1984-02-10 11:50:46** | `rmenus.rnc` 37,637 B | **1984-02-10 11:50:46** | `5d58da5beeef2976c1417fe04f5c3ac4f9a726a3` — **identical** |
| `WALT.RNC` 32,706 B | **1992-12-21 17:32:22** | `walt.rnc` 32,706 B | **1992-12-21 17:32:22** | `f60cf8dcd708aecf4a0773d8bff4a7130bf0715b` — **identical** |

Both members are byte-identical to the disc's files, and both disc records carry the ZIP members' DOS stamps to the second. The two files on the disc were extracted from this ZIP (or the ZIP was made from them and both kept their stamps — the bytes cannot tell which, but the direction that explains the disc is the first: a delivery of the two program files, unpacked onto the source tree, with the archive itself left beside them). The archive's own record, 15:12:01, is the moment the mastering machine received it; the volume was cut at 15:14:49. Whether `PD100295` is a date (10 February 1995, in the day-month-year order a British house would write) is not in the bytes; that a PC with PKZIP sat in the pipeline of a CD32 disc is — the first ZIP on a CD32 disc in this collection, and the `.WAV` names on the 27 music samples (chapter 06) are the second trace of that PC.

The two 1984 dates share a shape: `rally` and `rboot.bin` on 1984-02-01 at 13:29, twelve seconds apart; `rmenus.rnc` on 1984-02-10 at 11:50. If the PC's clock was eleven years behind, 1984-02-10 is 1995-02-10, the date in the ZIP's name, and 1984-02-01 is nine days earlier: the loader and the boot program built on the 1st, the menu program on the 10th, zipped and sent the same day. That is a hunch with three witnesses and it is written here as one. What is a byte is that the three newest programs on the disc carry the oldest dates on it.

## 5. The year cell

The PVD says 1992-12-21 and the `.TM` block on the same disc says 1993, so 1992 is false — as it is on Myth, by the same argument. The newest content is 1994-12-15 (`astdat.bin`). The ZIP, if its name is a date, says 1995-02-10, and its 1984 stamps are consistent with a clock eleven years behind that. The dump is 1996-12-24. The gamelist cell is **1994/1995**: the year the car frames were made, and the year the last two programs may have been. The floppy year of the 1992 game, if there was a floppy, is not on the disc — no bootblock, no 901,120-byte file, no `trackdisk` string, only an MFM encoder in a loader library that a CD32 cannot use.
