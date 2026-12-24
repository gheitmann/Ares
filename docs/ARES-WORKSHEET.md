# Ares 1.4.0.0 — Port-Worksheet (MediaPortal 1.39)

## Quelle

| | |
|---|---|
| Repo | `github.com/Mediaportal-Plugin-Team/Ares`, HEAD `3182ca4` "Ready for 1.39 Release" (Autor Wizard123) |
| Aufbau | `Ares\` (Skin: 439 XML, 1720 Bilder, Themes, Sounds), `Source Files\AresPlugin` (Prozess-Plugin, AnyCPU), `Font\`, `Backup\AresBackupRestore.exe`, `SkinSetting\SkinSettings.xml`, `Ares.xmp2` |

## Audit und Fixes

| Messung | vorher | jetzt |
|---|---|---|
| unbekannte Fonts | 15 | 0 |
| fehlende Includes | 1 (`TVSeries.Overlay.xml`) | 0 |
| unaufgeloeste Texturen | 77 | 0 |
| Bilder > 1920 | 0 | 0 |
| Parse-Fehler | 0 | 0 |

1. Fonts in `fonts.xml` als Aliasse ergaenzt (AvalonType Light / Hind Vadodara SemiBold).
2. Textur-Mapping (2 Durchgaenge, 55 + 9 Dateien): Topbar-/OSD-Symbole (`top_*`, `osd_*`, `osd_progress_back`), Buttons, Dialoge (`dialogue_*` → `button_focus/nofocus`), Playlist-/Sub-Eintraege, Sterne (`starbad/best`), Toggles, Scroll-Pfeile (`page_up/down_*`), `unwatched_icon` → `tvseries_UnWatched`, `preview.jpg` → `preview.png`, `DVDCase` → `dvdmask1`, `recording` → `recordingico`, `lock`, `bar_hor`, `MyAnime3\anime3_filmstrip_overlay.png`; tote astronomie.de-URLs und fehlende Einzelstuecke → `-`.
3. Import `TVSeries.Overlay.xml` (Datei nicht im Repo) entfernt.
4. **AresPlugin**: `ImagePlugin.cs` ist dekompiliert (JetBrains) und hatte `C:\ProgramData\Team MediaPortal\MediaPortal\...` fest verdrahtet (Skin-, Log-Ordner, Version.txt, AresSettingsBak.xml; 26 Vorkommen). Ersetzt durch `Config.GetFolder(Config.Dir.Skin|Log|Config)` mit `Path.GetFullPath` (portable MediaPortalDirs.xml hat gemischte Slashes → NotSupportedException ohne Normalisierung), `MpSkin/MpLog/MpData`-Properties, `Utils`-Referenz in `AresPlugin.csproj` ergaenzt. Build 0 Fehler.

## Tests

| Lauf | Ergebnis |
|---|---|
| x64, Plugin alt | `Main: Skin is Ares using theme default`, BasicHome mit Kacheln, 0 SKIN Missing; Plugin: `DirectoryNotFoundException ... C:\ProgramData\...\skin\Ares\media\btn\unfocus` |
| x64, Plugin neu | Plugin startet (`End starting` 225 ms), `AresPlugin.log` geschrieben, `PluginDefines.xml` enthaelt `#PluginTileList:...` |
| x86 | Skin laedt (`Main: Skin is Ares`), 0 SKIN Missing, Plugin startet (59 ms) |
| Hinweis | Movieweb-RSS tot (`Error pulling latest movie news` im Plugin-Log); LMH-Token bei leerer Bibliothek sichtbar |

## Paket

Template aus `Ares.xmp2` (`tools/xmp2_to_template.py`, `..\`-Praefix fuer alle 4372 LocalFileNames),
Version 1.4.0.999, MP-Dependency 1.4.0.0-1.999 WarnOnly.
MpeIndex `installable=2186`, `package.py` → 2186 Dateien, 92.930.262 B, SHA-256
`1fdadd937045bd553ebd3d41a3385063e028d8003dbf6a50fe014e1c6447b1e9`.
`mpei_install.py` x64: 4370 Dateien geschrieben, 2 uebersprungen.

## 1.4.1.0 (skin-ownership migration)

- 421 plugin payload files that plugin MPE1 packages installed under
  `%Skin%\Ares` were added to `Ares\` (536 payload entries for Ares across the
  plugin packages; 19 already present, 94 divergent existing files kept and 2
  stub layouts adopted).
- `classify_divergent.py`: 77 `different`, 7 binary, 10 controls-superset (kept),
  2 `stubs-only` (`movingpictures.xml`, `TVSeries.xml`, now with the plugins'
  invisible compatibility stub controls).
- Rebuilt with `tools/update_package.py --version 1.4.1.0`: appends the new skin
  files to `packaging/template.xml`, removes the duplicate `SkinSettings.xml`
  destination (the second AlwaysOverwrite entry from `Ares\SkinSettings.xml`
  could overwrite user settings despite the NeverOverwrite entry), runs
  MpeIndex and `tools/package.py`. Result: 2606 payload files, 104.448.543 B,
  SHA-256 `5ccb819cbf650a1e7ca3f76488eee66f6d2e90ec2b0bf8690ae3f00638399fe7`.
- `verify_ingest.py`: 0 duplicate destinations, 1 NeverOverwrite
  (SkinSettings.xml), 132 added XML parse, 1 unresolved import
  (`common.overlay.xml` from `TVSeries.ArtworkChooser.xml` and
  `TVSeries.Playlist.xml`; no runtime skin error).
- Standalone sweep x64/x86 (skin package alone): 56/56 plugin windows open,
  0 skin errors; 4 plugins log missing control ids from older Ares layouts
  (FritzBox `FritzManager.xml:4711`, MPEIPlugin `myextensions2.xml:10,11`,
  MyFilms `MyFilms.xml:22,2001-2003,2012`, ShowTimes `ShowTimesGUI.xml:51-53,55,56`).
  Their packages keep their own layouts until the Ares layouts define the controls.
