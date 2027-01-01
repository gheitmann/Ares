# Ares for MediaPortal 1.39

## Original project

- Original repository: https://github.com/Mediaportal-Plugin-Team/Ares
- Original author(s): Wizard123
- Licence: No licence file in the repository; all rights remain with the author.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Ares is a skin for MediaPortal with a tile based BasicHome (TV Guide, Moving
Pictures, TV Shows, Music, Recorded TV tiles), multiple themes (default, Apollo,
...) and its own process plugin **AresPlugin**, which builds the plugin tile list
from the tile images and provides a "latest movie news" feed property.

This repository is an **unofficial MediaPortal 1.39 port/fix** of the Ares skin
(`Mediaportal-Plugin-Team/Ares`, HEAD `3182ca4` "Ready for 1.39 Release",
author Wizard123).

## Version and package

| Item | Value |
|---|---|
| Version | **1.4.12.1** (upstream skin 1.4.0.0, theme default) |
| Package | `dist/Ares-1.4.12.1-MP139.mpe1` - 2607 payload files, 104,448,521 bytes |
| Skin | `%Skin%\Ares` (571 XML, 1996 images, themes, sounds) |
| Plugin | `%Plugins%\process\AresPlugin.dll` - AnyCPU, rebuilt |
| Fonts | `%Fonts%\AvalonTypeLight.ttf`, `HELN.TTF`, `HindVadodara-SemiBold.ttf`, `MediaPortalDefault.ttf` |
| Tool | `%Base%\AresBackupRestore.exe` |

## What the port changes

- `fonts.xml`: 15 undefined font names added (AvalonType Light / Hind Vadodara
  SemiBold aliases with matching heights).
- 77 missing textures mapped to Ares artwork (buttons, dialogs, progress bars,
  stars, toggles, playlist buttons, OSD symbols, page arrows) or dropped (`-`);
  dead astronomie.de URLs removed.
- Missing include `TVSeries.Overlay.xml` removed.
- `AresPlugin`: hard-coded `C:\ProgramData\Team MediaPortal\MediaPortal\...` paths
  replaced by `Config.GetFolder(Config.Dir.Skin / Log / Config)` + `Path.GetFullPath`
  so the plugin also works when the MediaPortal data folder is not the default
  (portable installs, custom data path); `Utils` reference added to the project.
- Package from `Ares.xmp2` via `tools/xmp2_to_template.py`, `MpeIndex`,
  `tools/package.py`: version 1.4.0.999, MediaPortal dependency 1.4.0.0 - 1.999
  (warning only), LocalFileName paths relative to the packaging folder.
- 1.4.1.0: the skin now owns the plugin layouts and media. 421 files that
  plugin MPE1 packages installed under `%Skin%\Ares` were added to `Ares/`
  (VeraControl, MyPipes, Frustration, ClickfinderProgramGuide, MySports,
  MyFilms, MyHexxagon, MyVideoImporter, MP-TVSeries, MovingPictures, Trakt and
  more); `movingpictures.xml` and `TVSeries.xml` carry the plugins' invisible
  compatibility stub controls. Rebuild with `tools/update_package.py
  --version 1.4.1.0` (appends new skin files to `packaging/template.xml`,
  drops the duplicate SkinSettings entry, runs MpeIndex and `tools/package.py`).
- 1.4.3.0: MPEIPlugin compatibility stub controls added to the Extensions layouts where the skin's older layout lacked the bound control ids (myextensions2.xml 9/10/11, myextensions2settings.xml 3, myextensions2info.xml 9); P4 sweep after standalone install into both portable clients: MPEIPlugin window 801 opens on all 21 complete skins x64 and x86 with 0 missing controls, 0 skin errors.
- 1.4.2.0: `Ares/FritzManager.xml` carries the FritzBox Feed label control
  (id 4711, property `headerLabel`) from the FritzBox plugin's Ares layout;
  FritzBox no longer logs a missing control id for Ares. Rebuild with
  `tools/update_package.py --version 1.4.2.0`.

## Verification

| Check | Result |
|---|---|
| Static audit of `Ares\` against 1.39 | 439 XML, 1720 images, 0 images > 1920 px, 0 parse errors, 0 unknown fonts, 0 missing imports, 0 unresolved textures (before: 15 fonts, 77 textures, 1 include) |
| Client x64 | `Main: Skin is Ares using theme default`, Basic Home renders (tiles TV Guide, MovingPictures, TVShows, Music, Recorded TV, power button, page dots), 0 `SKIN: Missing`; AresPlugin starts, writes `AresPlugin.log` and fills `#PluginTileList` in `PluginDefines.xml` |
| Client x86 | same skin load, 0 `SKIN: Missing`, AresPlugin starts |
| Before the plugin fix (x64) | `Unable to start plugin: AresPlugin.ImagePlugin exception: DirectoryNotFoundException ... C:\ProgramData\Team MediaPortal\MediaPortal\skin\Ares\media\btn\unfocus` |
| 1.4.1.0 standalone sweep x64/x86 | skin package alone in both portable 1.39 clients: 56/56 plugin windows open, 0 skin errors |

1.4.1.0 open items: four plugins log missing control ids from the older Ares
layouts (FritzBox `FritzManager.xml:4711`; MPEIPlugin `myextensions2.xml:10,11`;
MyFilms `MyFilms.xml:22,2001-2003,2012`; ShowTimes `ShowTimesGUI.xml:51-53,55,56`);
their packages keep their own layouts until the Ares layouts define the
controls. `TVSeries.ArtworkChooser.xml` and `TVSeries.Playlist.xml` import
`common.overlay.xml`, which Ares does not carry (no runtime skin error).
94 pre-existing Ares layouts that differ from the plugin copies stay unchanged
(77 different, 7 binary, 10 controls-superset).

Note: the bundled movie-news RSS URI (`movieweb.com/rss/movie-news`) is dead -
AresPlugin logs `Error pulling latest movie news from Movieweb.com.` (own log
file), all other functions work. With LatestMediaHandler enabled but an empty
library the BasicHome tile info shows the raw `#latestMediaHandler.*` token
(test-data gap, not a skin defect).

Origin and licence: see `NOTICE.md`.

## ShowTimes layout (1.4.4.0)

The skin now owns the ShowTimes layout: `Ares/ShowTimesGUI.xml` carries the per-skin layout ShowTimes 1.5.19 shipped, moved into the skin package. The older skin layout lacked the controls the plugin binds (listcontrol 50, headerLabel 51, detailsText 52, statusLabel 53, posterImage 55, fanartImage 56). ShowTimes 1.5.20 no longer ships skin files.

Package 1.4.4.0 rebuilt with the new layout (same payload file set). P4 sweep after standalone install into both portable clients: ShowTimes window 7111992 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-showtimes-fix-x64.log, logs/sweep-showtimes-fix-x86.log).

## MyFilms layout (1.4.5.0)

The skin carries the controls the MyFilms plugin binds (MyFilmsGUI.MyFilms [SkinControl] ids): `Ares/MyFilms.xml` now has invisible compatibility stubs for the bound ids the layout lacked (loadingImage 22, logos 2001, 2002, 2003, 2012). The stubs are 1x1 at -10,-10, visible no; no design changes. MyFilms 6.1.5.1 no longer ships skin files.

Package 1.4.5.0 rebuilt with the replaced layout member(s) (Ares/MyFilms.xml); bytes otherwise identical to the previous package. P4 sweep after standalone install into both portable clients: MyFilms window 7986 opens on x64 and x86, 0 missing controls, 0 skin errors; no MyFilms layout or control type errors in MediaPortal.log (logs/sweep-myfilms-final-x64.log, logs/sweep-myfilms-final-x86.log).

## WorldPlaces layout (1.4.6.0)

WorldPlaces 2.1.22 no longer installs skin files; the skin owns its WorldPlaces layouts. `Ares/WorldPlaces.xml`, `Ares/WorldPlacesOverlay.xml` now carry WorldPlaces 2.1.22 layouts from the plugin repository Skins/Ares: status label id 8, list facade view, map image id 51 (#WorldPlaces.LocationItemMapImage), zoom button id 5 (#WorldPlaces.TranslationZoomMap), overlay #WorldPlaces.OverlayImage/#WorldPlaces.OverlayFooter.

Package 1.4.6.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: WorldPlaces window 7981 opens on all 21 selectable skins x64 and x86, 0 missing controls, 0 skin errors (logs/sweep-wp-fix-x64.log, logs/sweep-wp-fix-x86.log).

## MyFilms detail layout compatibility (1.4.7.0)

MyFilms 6.1.5.1 no longer installs skin files; the skin owns its MyFilms layouts. `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml` now carry the invisible MyFilms compatibility stubs the plugin binds ([SkinControl] fields of MyFilmsDetail / MyFilmsDialogSetRating: facadePersons 50, facadeMovieThumbs 51, ImgMovieThumbsDir 1002, dummyFacadeMovieThumbsAvailable 45, BtnMaj/BtnFirst/BtnLast 107/106/105, BtnTraktMenu 110, ImgDetFilm/ImgDetFilm2 2024/2023, ImgID2001/2002/2003/2012, ImgDD 2072, m_SearchAnimation 2080, ImgFanart/ImgFanartDir 1000/1001; rating dialog LblRating 5) and the rating heading (id 2) is a fadelabel like the plugin's own layout. Stubs are 1x1 at -10,-10 with `visible no`; no design changes. 

Package 1.4.7.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: MyFilmsDetail window 7987 and MyFilmsDialogRating window 7988 open on all 21 selectable skins x64 and x86, 0 missing controls, 0 type errors, 0 skin errors (logs/sweep-myfilms-detail-x64.log, logs/sweep-myfilms-detail-x86.log).

## MailTip footer buttons (1.4.8.0)

The MailTip layout buttons were 180 px wide, so the localized labels (`Löschen/Papierkorb`, `Alle löschen`, `Anhänge speichern`, `Synchronisieren`) were clipped to about ten characters. The five footer buttons now use widths that fit their labels and keep their positions in the lower left row above the footer.

Package 1.4.8.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package. Portable x64 verification: MailTip window 7970 opens on Ares with 0 missing textures, 0 missing controls, 0 skin errors, and all five button labels render in full.

## HTPCInfo: hide rows without data (1.4.9.0)

HTPCInfo reports every sensor property as `n/a` when the machine has no sensor source, and its Details section printed its three TV device, three TV client and two optical drive rows even when those properties were empty. `HTPCInfo.xml`, `HTPCInfoOverview.xml`, `HTPCInfoGauges.xml` and `HTPCInfoDetails.xml` now bind those rows to their properties with `string.equals()` visibility conditions, so unavailable sensor and device rows are not drawn.

Package 1.4.9.0 rebuilt with the replaced layout members; bytes otherwise identical to the previous package. Portable x64 verification: HTPCInfo window 7972 opens on Ares with real CPU, memory, drive and uptime values, 0 missing textures, 0 missing controls, 0 skin errors; no `n/a` sensor lines.

## ClickfinderProgramGuide: empty category label (1.4.10.0)

The categories layout printed the literal `#CategorieGroup` when the plugin had not set the property yet (Highlights and preview states). `ClickfinderProgramGuideCategories.xml` now shows the `#CategorieGroup` label only when the property has a value (`string.equals(#CategorieGroup)`).

Package 1.4.10.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package. Portable x64 verification: ClickfinderProgramGuide Highlights window opens on Ares with seeded highlights (HERMES_CPG_TIPP, HERMES_CPG_HIGHLIGHT), no unresolved property tokens, 0 missing textures, 0 missing controls, 0 skin errors.

## ShowTimes: unavailable API usage label (1.4.11.0)

ShowTimes writes the provider usage summary (`#st_api_usage`) when it can reach the usage endpoint; with an offline or rejected key the value is `n/a`. `ShowTimesGUI.xml` now shows the usage label only while the property is set and not `n/a`.

Package 1.4.11.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package. Portable x64 verification: ShowTimes window 7111992 opens on Ares with a cached fixture schedule (today and tomorrow, two movies), no `n/a` label, 0 missing textures, 0 missing controls, 0 skin errors.

## MyTorrents: web hint while the web page is off (1.4.12.0)

With the MyTorrents web page disabled the plugin sets `#MyTorrents.WebAddress` to `(turn it on: Configuration > Background)`. `MP-MyTorrents.xml` now hides the four web hint labels while the property contains `turn it on`, so the window no longer invites the user to open a page that is not running.

Package 1.4.12.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package. Portable x64 verification: MyTorrents window opens on Ares connected to the local Transmission fixture (1 torrent, download folder shown), 0 missing textures, 0 missing controls, 0 skin errors.

## MediaPortal 1.39 REVIEW baseline fixes (1.4.12.1)

MediaPortal 1.39 skin layout fix.

* Add `SkinInfo.xml` (window 7982, MediaPortal.Plugins.mySkinInfo.GUISkinInfo) with the contract controls 0, 1, 2 and 3 (skin info page with Back control). The skin previously had no layout for window 7982, so the plugin window fell back to the missing-skin-file screen.
* Package 1.4.12.1 rebuilt with the added payload member; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86); the SkinInfo window opens with the skin info page and Escape returns to Basic Home.
