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
