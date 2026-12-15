# NOTICE

Ares for MediaPortal 1.39 is an unofficial community port/fix of the Ares skin
and its AresPlugin.

## Original project

- Name: Ares for MP1 (skin "Ares" + AresPlugin)
- Source: https://github.com/Mediaportal-Plugin-Team/Ares (HEAD 3182ca4
  "Ready for 1.39 Release")
- Author: Wizard123
- Licence: no licence file in the repository; all rights remain with the author.

## Changes made for this port

1. `Ares/fonts.xml`: 15 font names referenced by the skin but never defined
   (font8, font101, font111, font121, font181, font181bold, font16bold, font32,
   font24, fontB11, TitanLight12, TitanLight16, mediastream13, Label, Menutitle)
   added as aliases (AvalonType Light / Hind Vadodara SemiBold with matching heights).
2. 77 missing textures mapped to Ares' own artwork (buttons, dialogs, progress
   bars, stars, toggles, playlist buttons, OSD symbols, page arrows, ...) or
   dropped (`-`) where no counterpart exists; the dead astronomie.de URLs removed.
3. Missing include `TVSeries.Overlay.xml` removed (file not part of the repository).
4. `Source Files/AresPlugin/ImagePlugin.cs`: the hard-coded
   `C:\ProgramData\Team MediaPortal\MediaPortal\...` paths (skin dir, log dir,
   version/backup files) replaced by `MediaPortal.Configuration.Config.GetFolder`
   (Config.Dir.Skin / Log / Config) normalised with `Path.GetFullPath`; a
   `Utils` reference was added to `AresPlugin.csproj` (Config lives there).
   Without this the plugin threw `DirectoryNotFoundException` whenever the
   MediaPortal data folder was not the default `C:\ProgramData` location.
5. Package generated from `Ares.xmp2`: version 1.4.0.999, MediaPortal dependency
   widened to 1.4.0.0 - 1.999 (warning only), LocalFileName paths rewritten
   relative to the packaging folder.

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
