# -*- coding: utf-8 -*-
# Copyright (c) 2026 Uğur ERGÜN
# SPDX-License-Identifier: GPL-3.0-or-later
"""English legal documents and the bilingual copyright notices of Ugur AI.

The Turkish documents live in Ugur AI.py (_legal_* functions). This module
holds the English counterparts (README, THIRD_PARTY_NOTICES, ASSET_SOURCES,
Licenses/en/*) plus COPYRIGHT.md (English) and TELIF.tr.md / LISANS.tr.md
(Turkish). Keep both languages in sync: when a fact changes, change it in
Ugur AI.py and here, and bump the document version in both.

Placeholders: __LEGAL_DOCS_VERSION__ is replaced by the caller.
"""

README_EN = r"""# Ugur AI

Version: 1.0.0
Document version: __LEGAL_DOCS_VERSION__

> Turkish version of this file: `README.md`.
> The copy in `%APPDATA%\Ugur AI` is refreshed automatically when the
> application starts. Do not write personal notes into it; an update
> overwrites it.

## Statement of independence

Ugur AI is an independent project. It is not affiliated with, supported
by or endorsed by any phone manufacturer, operating system provider,
application platform or any other trademark owner named in this
document, and it is not their product.

Third-party names are used in this document and in the program only to
describe: which file format is opened, which external tool is run or
which service is contacted. All trademarks belong to their owners.

Windows is a trademark of Microsoft. Ugur AI and its PC Tools
application are not affiliated with Microsoft, and are not supported or
endorsed by Microsoft. The name Windows is used only descriptively, to
say that PC Tools is meant for Windows and which system component is
used; the Windows logo or window logo is not used.

## What is this program?

Ugur AI is a personal application shell with a Turkish and English
interface that runs on the Windows desktop inside a single phone-shaped
window. It is written with Python and PySide6/Qt. Its own applications
open from one home screen; data is stored on the user's own computer by
default. The application starts in English by default; Turkish can be
chosen on the first-run screen or in Settings and is remembered.

## How it was made, and AI assistance

Ugur AI was created by Uğur ERGÜN together with Meta AI (an AI assistant
by Meta Platforms, Inc.), in a kind of joint effort; a large part of the
code, interface texts and documents was produced with Meta AI's help.
Some later edits and documentation work also used other AI coding
assistants. All project management, direction, selection and publication
decisions belong to Uğur ERGÜN. Meta Platforms, Inc. is not affiliated
with this project and does not support or endorse it.
The copyright status of AI-generated output differs between countries;
the license in these documents is granted to the extent of the rights
held by Uğur ERGÜN. Details: `COPYRIGHT.md` / `TELIF.tr.md`.

## A distinctive visual identity

- Application icons are not taken from an external icon set; they are
  drawn in code with QPainter, and their gradient colors adapt to the
  dominant tone of the selected wallpaper.
- Wallpapers are generated in code and carry their own names (Prism,
  Midnight, Ocean, Sunset and so on).
- The window has a drag pill on top, the "Ugur AI" signature below and a
  home-return line.
- The bottom shortcut bar, the status bar, application transitions and
  animations are defined with measurements and behavior specific to this
  project.
- In the Turkish interface the applications are called Telefon,
  Mesajlar, Mail, Fotoğraflar, Eğlence, Dönüştürücü, Notlar, Hava Durumu,
  Ayarlar and PC Araçları (Phone, Messages, Mail, Photos, Entertainment,
  Converter, Notes, Weather, Settings and PC Tools).

In promotion and screenshots this identity is kept: the program is not
presented as the product of another platform, no logos or badges of
other brands are used, and the Ugur AI name stays visible in
screenshots.

## Applications

### Phone
Identity card (username and security tag), friends list and incoming
requests. The call screen is a local interface flow; it does not place a
real phone call over a carrier network.

### Messages
Local conversations and messages. Cloud relay is off and not configured
by default; it does not send real SMS.

### Mail
Multi-account mail over IMAP/SMTP. TLS and certificate verification are
mandatory on connections. The application password is not written to a
file; it is stored with keyring in Windows Credential Manager. For the
optional encrypted local database the SQLCipher package is installed
separately.

### Photos
Local gallery, cropping and editing, wallpaper selection. Photos are
stored on the user's device.

### Entertainment
Local music and video playback; radio/TV addresses and lists that the
user adds. The program contains no ready-made stream list or stream
address. The right to listen to or watch the streams that are added
belongs to the user.

### Converter
Conversions of images, audio, video, documents, text/data, e-books,
archives and encodings. Built-in conversions use the Python standard
library, PySide6/Qt and, if present, Pillow. FFmpeg for audio/video,
LibreOffice for Office documents, Calibre for e-books and 7-Zip for
7z/rar are not bundled; they are run only if installed on the user's
computer, or installed by the user with winget on request. Before
installation a separate approval window showing the license link opens;
if the user does not accept, the installation does not start and the
winget agreement-acceptance flags are not used. Passwords, DRM and copy
protection are not bypassed. The user should only convert files they
have the right to.

### Notes
Local notes made of text, image and voice-recording blocks. Voice
recording needs microphone permission and is stored on the device.

### Weather
Location search and forecast data come from the Open-Meteo service.
Weather data by Open-Meteo.com (adapted) · CC BY 4.0.
The free endpoints are for non-commercial use according to the service
terms; before commercial distribution the current terms and a suitable
plan must be checked.

### Settings
Profile and identity, appearance, wallpaper, home screen layout,
application behavior, Turkish/English language choice, about and license
information.

### PC Tools
System information for Windows, links to driver download pages, updates
with winget, speed-up and bootable USB preparation. It is not an
official tool connected to Microsoft.
- Speed Up PC: applies speed-up settings for Windows. Chris Titus Tech
  WinUtil is not bundled; if the user accepts on the approval screen, a
  pinned version is downloaded from the official source, its hash is
  verified and it is run as administrator.
- Prepare Format USB: prepares a bootable USB for a Windows 11 ISO.
  Rufus is not bundled; a pinned version is downloaded from the official
  source and its signature is verified. Writing the USB erases the data
  on the selected drive; check the drive and the ISO file carefully.
- Application updates: the Updates card does not start an update by
  itself. First the `winget upgrade --include-unknown` list and an
  approval window are shown. The bulk update runs in a visible console
  with `winget upgrade --all --include-unknown`, without agreement
  acceptance flags; if a package or source agreement is asked, the user
  decides in the console.
- These tools can change system settings. Do not run them without
  making a backup and reading what will be applied.

## Running and packaging notes

- The source code needs Python and PySide6/Qt. This release is packaged
  with PySide6/Qt/shiboken6 6.12.1 and the FFmpeg 9.0.2 (n9.0.2)
  libraries that ship with Qt Multimedia; the actual versions are written
  to `Licenses/00-RUNTIME-INVENTORY.txt` at startup.
- Pillow 13.0.0 and psutil 7.2.2 are embedded in the package. Mail needs
  keyring 25.7.0. SQLCipher is optional and not in the package. requests
  2.34.2 is embedded; it runs only if the closed cloud relay is enabled.
- The portable package is a single-file portable exe (PyInstaller
  onefile); the Python and Qt libraries are embedded in the exe. The Qt
  DLLs are unpacked on every run into a temporary `_MEI` folder; UPX is
  not used. Anyone who wants to use Qt with a modified version can
  rebuild the exe with the source code and `build_portable.py`.
- README, THIRD_PARTY_NOTICES and the Licenses folder are also in the
  root of the source repository and of the release page. The copy in
  AppData does not replace them.

## Data location

User data and documents are kept in `%APPDATA%\Ugur AI`: settings,
messages, friends, photos, notes and note media, weather, entertainment
library, mail account records and mail cache. Mail passwords are not in
this folder; they are in Windows Credential Manager.

Settings > Reset All Settings deletes this folder and the stored mail
passwords and restarts the program as if it were installed for the first
time. Your own files are not deleted.

The following documents are kept up to date in the same folder:
- `README.md` (Turkish) and `README.en.md` (this file)
- `THIRD_PARTY_NOTICES` and `THIRD_PARTY_NOTICES.en`
- `ASSET_SOURCES.md` and `ASSET_SOURCES.en.md`
- `Licenses/` (Turkish component notes, full license texts and license
  files copied from installed packages) and `Licenses/en/` (English
  component notes)

## Privacy and network connections

- The Converter does not send files to an online service.
- Weather: at startup and about every 10 minutes while the program stays
  open, the program queries Open-Meteo for the selected location
  (default: Ankara); you do not need to open the Weather application.
  The location search text and coordinates are sent to Open-Meteo.
- Mail connects to the mail servers defined by the user.
- Entertainment connects to the stream addresses the user adds.
- If approved, WinUtil and Rufus are downloaded from their official
  sources; winget updates and driver pages connect to the relevant
  providers.
- Cloud message relay is off; if enabled, it connects to the configured
  server.

## Licenses

Ugur AI's own code is under the GNU General Public License version 3 or
later (GPL-3.0-or-later); the full text is in the `LICENSE` file. This
license gives the right to use, study, modify and redistribute the code.
Notices for third-party components are in `THIRD_PARTY_NOTICES`;
per-component details and the full license texts (`GPL-3.0.txt`,
`LGPL-3.0.txt`, `LGPL-2.1.txt`, `Apache-2.0.txt`, `MPL-2.0.txt`) are in
the `Licenses` folder. You can also look at Settings > Licenses and
Copyrights inside the program. The authoritative text of the GPL is the
English one; the Turkish file `LISANS.tr.md` is only an information
note.

## Disclaimer

The program is provided as is. In particular operations such as USB
writing, speed-up settings and bulk updates may cause data loss or
system changes; reading the approval screens and making backups is the
user's responsibility.

## Maintenance of the documents

- The source of every visual is recorded in `ASSET_SOURCES.md`.
- Notices for third-party components are kept in `THIRD_PARTY_NOTICES`
  and in the `Licenses` folder.
- The address, hash/signature information and license of externally
  pinned tools are written together in the same record.
"""

THIRD_PARTY_NOTICES_EN = r"""THIRD_PARTY_NOTICES
Ugur AI 1.0.0
Document version: __LEGAL_DOCS_VERSION__

Turkish version: THIRD_PARTY_NOTICES

This file covers the whole Ugur AI program: the home screen and all
applications (Phone, Messages, Mail, Photos, Entertainment, Converter,
Notes, Weather, Settings, PC Tools). Ugur AI's own code is not the
subject of this notice; its own license is stated separately in the
LICENSE file.

This file is not legal advice. Its purpose is to make visible the
components that are used, their licenses and their distribution terms.

IMPORTANT DISTRIBUTION NOTE
The copy of this file inside AppData/Ugur AI is a copy that is
accessible on the user's device. The same documents are also in the
repository root, on the release page and inside the exe; the AppData
copy does not replace them. Compliance is checked against the list of
files, DLLs and plugins that actually enter the package, not against the
import list.

Per-component details are in the Licenses folder (Turkish) and
Licenses/en (English). The full license texts are the files
Licenses/GPL-3.0.txt, LGPL-3.0.txt, LGPL-2.1.txt, Apache-2.0.txt and
MPL-2.0.txt. If the application finds license files of installed Python
packages at startup, it copies them under Licenses/installed and writes
the versions into Licenses/00-RUNTIME-INVENTORY.txt.

======================================================================
A. COMPONENTS THAT ENTER / CAN ENTER THE PACKAGE
======================================================================

1) Python
   Use: Programming language and standard library (imaplib, smtplib,
   email, ssl, sqlite3, zipfile, tarfile and others).
   License: Python Software Foundation License (PSF).
   Source: https://docs.python.org/3/license.html
   Note: The copyright and license notice is preserved. If the
   installed Python's LICENSE file is found, it is copied under
   Licenses/installed.

2) PySide6, Qt and shiboken6
   Use: Interface (QtCore, QtGui, QtWidgets), media playback and
   metadata (QtMultimedia, QtMultimediaWidgets), PDF (QtPdf), SVG
   (QtSvg), QtNetwork, QtOpenGL and the plugins that enter the package.
   License: This project uses them under the open-source LGPLv3 option.
   Qt for Python also offers GPL and commercial options; the one chosen
   here is LGPLv3.
   Packaging note: PySide6/Qt/shiboken6 6.12.1. The real version is
   written to the startup inventory; if the version changes, the
   notices are updated.
   Source: https://doc.qt.io/qtforpython-6/licenses.html
   Distribution terms:
   - The distribution is a single-file portable exe (PyInstaller
     onefile). The Qt, PySide6 and shiboken6 DLL/.pyd files are unpacked
     on every run into the %TEMP%\\_MEI... folder, which is recreated
     each time. There is no UPX, renaming, integrity lock or signature
     lock.
   - A user who wants to run with a modified Qt can rebuild the exe with
     the source code and build_portable.py.
   - The full texts of LGPLv3, GPLv3 and LGPLv2.1 (Licenses/LGPL-3.0.txt,
     GPL-3.0.txt, LGPL-2.1.txt) and the third-party notices of
     Qt 6.12.1 (under Licenses/installed-files) are in the package and
     in the repository.
   - The complete corresponding source code of these components must be
     offered by the person distributing the binary package on the same
     release page, or provided with a written offer (LGPLv3/GPLv3
     requirement).
   - The program's own license text cannot restrict the right to modify
     the LGPL components and to reverse engineer for debugging such
     modifications.

3) FFmpeg libraries that ship with Qt Multimedia
   Use: avcodec-63.dll, avformat-63.dll, avutil-61.dll,
   swresample-7.dll, swscale-10.dll that ship with Qt for playback and
   metadata.
   License: LGPLv2.1 or later; may also contain BSD components.
   Packaging note: FFmpeg 9.0.2 (n9.0.2) that ships with Qt Multimedia.
   Source: https://ffmpeg.org/legal.html
   Note: The Converter's external ffmpeg.exe program is not bundled;
   this does not mean the libraries that ship with Qt are absent. These
   DLLs are in the package. The full LGPL-2.1 text is in
   Licenses/LGPL-2.1.txt; the corresponding FFmpeg source code must be
   offered by the distributor.

4) QtPdf and Qt third-party components
   Use: PDF viewing/conversion and internal components of Qt modules
   (such as PDFium, Abseil, FreeType).
   License: Varies by component; the license files and third-party
   notices of Qt 6.12.1 are copied under Licenses/installed-files.
   Source: https://doc.qt.io/qt-6/licenses-used-in-qt.html

5) Pillow 13.0.0 (embedded in the package)
   Use: Image reading/writing, GIF frames, EXIF and filters.
   License: HPND (MIT-CMU). The copyright notice is preserved.
   Source: https://python-pillow.org/
   Note: The Pillow wheel contains its own imaging libraries; the
   license file of the installed package is copied under
   Licenses/installed.

6) psutil 7.2.2 (embedded in the package)
   Use: Fallback information path for disk partitions and running
   processes.
   License: BSD 3-Clause.
   Copyright: Copyright (c) 2009, Jay Loden, Dave Daeschler,
   Giampaolo Rodola.
   Source: https://github.com/giampaolo/psutil

7) keyring 25.7.0 (embedded in the package)
   Use: Storing the mail application password and the encrypted
   database key in Windows Credential Manager.
   License: MIT.
   Source: https://github.com/jaraco/keyring
   Dependencies (embedded in the package): jaraco.classes 3.4.0,
   jaraco.context 6.1.2, jaraco.functools 4.6.0 (MIT) and
   pywin32-ctypes 0.2.3 (BSD 3-Clause). The license files are copied
   under Licenses/installed.

8) requests 2.34.2 and its dependencies (embedded in the package)
   Use: HTTP request to the configured message server. It runs only if
   the closed cloud relay is enabled; in the default configuration the
   cloud is off.
   License: Apache License 2.0 (full text Licenses/Apache-2.0.txt).
   Source: https://requests.readthedocs.io/
   Dependencies: urllib3 2.8.1 (MIT), certifi 2026.11.20 (MPL-2.0; full
   text Licenses/MPL-2.0.txt), charset-normalizer 3.5.3 (MIT),
   idna 3.22 (BSD 3-Clause). Their notices and license files are kept
   under Licenses/installed.

9) SQLite
   Use: Local mail cache (through Python sqlite3).
   License: Public domain.
   Source: https://www.sqlite.org/copyright.html

10) sqlcipher3 0.5.4 / pysqlcipher3 (optional)
    Use: Encrypted mail database option. If it is not installed and the
    option is switched on, the program warns; it does not silently fall
    back to unencrypted storage.
    License: The Python bindings are under the zlib/libpng license; the
    underlying SQLCipher library is under a BSD-style license (Zetetic
    LLC).
    Source: https://github.com/coleifer/sqlcipher3 and
    https://www.zetetic.net/sqlcipher/

======================================================================
B. TOOLS NOT IN THE PACKAGE, INSTALLED BY THE USER / DOWNLOADED WITH
   APPROVAL
======================================================================

11) Chris Titus Tech WinUtil 26.12.13
    Use: Speed Up PC (for Windows). Not bundled; if the user accepts on
    the approval screen, the pinned version is downloaded from the
    official GitHub release, its SHA-256 hash is verified and it is run
    as administrator.
    Copyright: Copyright (c) 2022 CT Tech Group LLC
    License: MIT. The full text is in Licenses/10-WinUtil-MIT.txt.
    Source: https://github.com/ChrisTitusTech/winutil
    Note: Tweak IDs are taken from the WinUtil configuration schema.
    This program is not affiliated with Chris Titus Tech; using WinUtil
    does not mean it is endorsed.

12) Rufus 4.9
    Use: Prepare Format USB (writing a bootable USB for a Windows 11
    ISO). Not bundled; the pinned version is downloaded from the
    official source and is not used if its Authenticode signature
    (Akeo Consulting) cannot be verified.
    License: GNU GPL v3 or later.
    Source: https://github.com/pbatard/rufus
    Note: Rufus is run as a separate program; it is not distributed with
    this program. If the form of distribution changes, the GPL terms are
    evaluated separately.

13) FFmpeg program (ffmpeg.exe)
    Use: Audio/video in the Converter. The program installed by the user
    is run; the user installs it with winget on request (the Gyan build
    is GPL).
    License: Depending on the build, LGPLv2.1+ and optional GPL parts.
    Source: https://ffmpeg.org/legal.html

14) LibreOffice
    Use: Office documents in the Converter (soffice).
    License: MPLv2.
    Source: https://www.libreoffice.org/licenses/

15) Calibre
    Use: E-books in the Converter (ebook-convert). DRM is not removed.
    License: GPLv3.
    Source: https://calibre-ebook.com/about

16) 7-Zip
    Use: Writing 7z and opening 7z/rar in the Converter.
    License: LGPL; the RAR extraction code is also subject to the unRAR
    restriction.
    Source: https://www.7-zip.org/license.txt
    Note: Creating RAR is allowed only with RARLAB software or a
    license; this program does not create RAR.

17) winget, PowerShell, Windows system tools and driver pages
    Use: Updates, system information, running as administrator and
    links to the official NVIDIA/AMD/Intel driver pages.
    Note: These are components of the operating system or of the
    relevant provider; they are not bundled and not distributed with
    this program. Their names are used only descriptively. In bulk winget
    updates the agreements are not accepted automatically on the user's
    behalf; after the list and the approval a visible console opens.
    When a missing tool is installed from the Converter, the acceptance
    flags are used only after the approval that shows the license link.

======================================================================
C. ONLINE DATA AND SERVICES
======================================================================

18) Open-Meteo
    Use: Weather forecast and location search.
    Data license: CC BY 4.0. The visible attribution and license link in
    the interface are not removed:
    Weather data by Open-Meteo.com (adapted) · CC BY 4.0
    https://open-meteo.com/ · https://creativecommons.org/licenses/by/4.0/
    Note: The free endpoints are for non-commercial use according to the
    service terms. The source of the location search data may include
    GeoNames (CC BY); the attribution chain is preserved.
    Source: https://open-meteo.com/en/licence

19) The user's mail servers and stream addresses
    Mail connects to the IMAP/SMTP servers defined by the user.
    Entertainment connects to the radio/TV addresses the user adds; the
    program contains no ready-made list or stream address. The license
    of a list does not grant the broadcast rights of the streams in it.

======================================================================
D. IMAGES, ICONS, FONTS
======================================================================

- Application icons and the pointer cursor are drawn in code with
  QPainter; no base64-embedded images and no external icon set are
  used. The other cursors are Qt standard cursors.
- The application icon file (assets/ugur_ai.ico and ugur_ai.png) is
  generated by tools/make_icon.py in this repository; it contains no
  external image.
- Wallpapers are generated in code. Photos chosen by the user are the
  user's own files.
- No font file is distributed; the Windows system font (Segoe UI, or
  Arial if missing) is used. Emoji are drawn with the operating system's
  font.
- The source of every visual is recorded in ASSET_SOURCES.md.

======================================================================
E. FILE FORMATS AND CODECS
======================================================================

Writing extension names is descriptive use. A format being free to open
does not mean every codec inside it is patent-free.

- Images: PNG, JPG/JPEG/JFIF, GIF, WebP, AVIF, SVG, BMP/DIB, ICO,
  PPM/PGM/PBM, XBM/XPM, TGA, TIFF are open or their patents have
  expired. HEIC/HEIF (HEVC), JP2/J2K, DDS and PSD are read only if
  supported; no codec is bundled.
- Audio/video: FLAC, OGG/OGA, OPUS, OGV, WEBM, MKV/MKA, WAV, AIFF, MIDI,
  WavPack are open; the MP3 patent program ended in 2017. The H.264,
  HEVC and AAC codecs inside containers such as MP4, M4A, M4V, MOV, 3GP,
  MPG, TS may be subject to patent pools. Closed formats are read only
  as sources, with the user's FFmpeg.
- Documents: PDF (ISO 32000; free license for the necessary patents),
  DOCX/XLSX/PPTX (Office Open XML; Microsoft Open Specification
  Promise), DOC/XLS/PPT (same pledge), ODT/ODS/ODP (OpenDocument), RTF.
  PAGES, NUMBERS and KEY are closed formats; they are read only if the
  user's LibreOffice supports them, never written.
- E-books/archives: EPUB and FB2 are open, CBZ is ZIP-based. MOBI, AZW
  and AZW3 are closed formats; conversion is done with the user's
  Calibre. ZIP, TAR, GZ, BZ2, XZ are open; for 7Z and RAR see the 7-Zip
  note above. B64/BASE64 and HEX are encodings.
- Text/data extensions are plain text or open standards; the copyright
  in the content, especially in code files, belongs to its owner.

======================================================================
F. TRADEMARKS AND OVERALL LOOK
======================================================================

This program is independent; it is not affiliated with the owners of
phone, operating system or platform trademarks and is not endorsed by
them. Windows is a trademark of Microsoft; PC Tools is not affiliated
with Microsoft, the name Windows is used only descriptively and no
Windows/window logo is used.
No comparison with another product is made in promotion, and no logos of
other brands are used. In the overall look of the phone frame, home
screen, bottom shortcut bar, status bar, home-return line and
application icons, the differences specific to this project (icons drawn
in code and adapted to the wallpaper, the Ugur AI signature, the top
drag pill, Turkish application names, own wallpaper names) are kept and
increased. Detail: Licenses/en/17-Trademarks-and-overall-look.txt

======================================================================
G. WHAT THE PACKAGE CONTAINS AND DISTRIBUTION
======================================================================

Ugur AI's own code is under the GNU GPL version 3 or later
(GPL-3.0-or-later); the full text is in the LICENSE file. The source
code is in the GitHub repository where the program is published. The
program was created by Uğur ERGÜN together with Meta AI (see
COPYRIGHT.md); Meta Platforms, Inc. is not affiliated with it.

Components embedded in the portable exe (PyInstaller onefile):
- The Python 3.12.10 standard library (PSF License)
- PySide6 / Qt / shiboken6 6.12.1: QtCore, QtGui, QtWidgets,
  QtMultimedia, QtMultimediaWidgets, QtPdf, QtSvg, QtNetwork, QtOpenGL
  and QtQml/QtQuick; plugins: platforms, styles, imageformats,
  iconengines, multimedia, networkinformation, tls, generic; Qt translation files (.qm)
- The FFmpeg 9.0.2 libraries that ship with Qt Multimedia: avcodec-63,
  avformat-63, avutil-61 (LGPLv2.1+). swresample-7 and swscale-10 also
  ship with Qt; this list is updated if the package contents change.
- Pillow 13.0.0 (HPND/MIT-CMU)
- psutil 7.2.2 (BSD 3-Clause)
- keyring 25.7.0, jaraco.classes 3.4.0, jaraco.context 6.1.2,
  jaraco.functools 4.6.0 (MIT), pywin32-ctypes 0.2.3 (BSD 3-Clause)
- requests 2.34.2 (Apache-2.0), urllib3 2.8.1 (MIT),
  certifi 2026.11.20 (MPL-2.0), charset-normalizer 3.5.3 (MIT),
  idna 3.22 (BSD 3-Clause)
- Microsoft Visual C++ runtime DLLs (VCRUNTIME140, MSVCP140), OpenSSL 3
  (libssl-3, libcrypto-3; for the Python ssl module; Apache-2.0,
  Licenses/Apache-2.0.txt) and opengl32sw.dll (Mesa llvmpipe software
  OpenGL; MIT and Boost Software License 1.0, notice in the Qt
  third-party list under Licenses/installed-files/Qt-6.12.1)

Not embedded in the package: ffmpeg.exe, LibreOffice, Calibre, 7-Zip,
Rufus, WinUtil, sqlcipher3/pysqlcipher3, QtWebEngine.

What must be observed in distribution:
- The person distributing the binary package provides the source code
  and the LICENSE file on the same release page, as GPL-3.0-or-later
  requires.
- The complete corresponding source code of the components under
  LGPLv3/LGPLv2.1 - Qt, PySide6, shiboken6 and FFmpeg (including the Qt
  6.12.1 source archive and the FFmpeg 9.0.2 source that Qt uses) - must
  be offered on the same release page, or a written offer must be made.
  A link to a general download page alone is not considered enough.
- The full license texts (GPL-3.0.txt, LGPL-3.0.txt, LGPL-2.1.txt,
  Apache-2.0.txt, MPL-2.0.txt) and the Qt 6.12 third-party notices
  (Licenses/installed-files/Qt-6.12.1) stay in the package and in the
  repository.
- Signing the exe gives trust but does not replace the license
  obligations.
"""

ASSET_SOURCES_EN = r"""# ASSET_SOURCES

Document version: __LEGAL_DOCS_VERSION__

Turkish version: `ASSET_SOURCES.md`

This record shows the source of the visual items inside Ugur AI.
If a new image, icon, logo, font or sound is added, its source, author
and license are entered in this file first; an item with no record does
not enter the program.

| Item | Source | License / note |
| --- | --- | --- |
| Application icons | Drawn in code with QPainter (paint_*_symbol) | This project's code; no external icon set |
| PC Tools icon | Drawn in code with QPainter (monitor and wrench) | This project's code; not a Windows/window logo |
| Icon colors | Gradient definitions in the code, adapted to the wallpaper tone | This project's code |
| Pointer cursor | Drawn in code with QPainter | This project's code |
| Other cursors | Qt standard cursors | Qt license (LGPLv3 option) |
| Wallpapers | Color blobs generated in code; Prism, Midnight, Ocean, Sunset etc. | This project's code |
| Application icon file (exe/window) | Generated by tools/make_icon.py with Pillow (geometric shapes only) | This project's code; contains no external image |
| User photos | The user's own files | Rights belong to the user |
| Font | Windows system font (Segoe UI, or Arial if missing) | No font file is distributed |
| Emoji | Operating system emoji font | No font file is distributed |
| Embedded images | None; no base64 images are used | - |
| Ready-made stream list | None; the user adds the addresses | Rights belong to the user |
| Ready-made music/video | None; the user chooses the files | Rights belong to the user |

Overall look rule: the distinctive differences in the icons, the bottom
shortcut bar, the status bar and the transition animations are kept and
increased. No icon set, wallpaper or logo of another platform is used;
no comparison is made in promotion.
"""

# ---------------------------------------------------------------------------
# Licenses/en/*  (component notes, English)
# ---------------------------------------------------------------------------

_BSD_PSUTIL = r"""BSD 3-Clause License

Copyright (c) 2009, Jay Loden, Dave Daeschler, Giampaolo Rodola
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in
   the documentation and/or other materials provided with the
   distribution.
3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived
   from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN
ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
POSSIBILITY OF SUCH DAMAGE.
"""

_MIT_WINUTIL = r"""MIT License

Copyright (c) 2022 CT Tech Group LLC

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS
BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN
ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

LICENSE_FILES_EN = {
    "01-Python-PSF.txt": r"""Python
Use: Language and standard library.
License: Python Software Foundation License (PSF).
Source: https://docs.python.org/3/license.html
Distribution note: The copyright and license notice is preserved. If the
installed Python's LICENSE file is found, it is copied under
Licenses/installed. The packaged Python version is written to
Licenses/00-RUNTIME-INVENTORY.txt; when the version changes, this record
changes too.
""",
    "02-PySide6-Qt-shiboken6.txt": r"""PySide6 / Qt / shiboken6 6.12.1
Use: QtCore, QtGui, QtWidgets, QtMultimedia, QtMultimediaWidgets, QtPdf,
QtSvg, QtNetwork, QtOpenGL, QtQml/QtQuick and the plugins that enter
the package. Qt Virtual Keyboard is GPLv3/commercial licensed (not LGPL)
and is not packaged.
License: This project uses the LGPLv3 option. Qt for Python also offers
GPL and commercial options.
Packaging note: 6.12.1. The real version is written to the startup
inventory.
Source: https://doc.qt.io/qtforpython-6/licenses.html
Distribution note:
- Onefile portable exe distribution; no UPX. The Qt DLL and .pyd files
  are unpacked on every run into the %TEMP%\_MEI... folder, which is
  recreated each time. To run with a modified Qt, the exe is rebuilt
  with the source code and build_portable.py.
- There is no integrity or signature lock that rejects a modified Qt.
- The full texts of LGPLv3, GPLv3 and LGPLv2.1 are in
  Licenses/LGPL-3.0.txt, GPL-3.0.txt and LGPL-2.1.txt. The license files
  copied from installed packages are under Licenses/installed; the
  third-party notices of Qt 6.12 are under
  Licenses/installed-files/Qt-6.12.1.
- The complete corresponding source code must be offered by the
  distributor on the same release page, or provided with a written
  offer.
- The program's own license text cannot restrict the right to modify the
  LGPL components and the right to reverse engineer for debugging.
""",
    "02a-PySide6-LGPLv3-choice.txt": r"""PySide6 / Qt: license chosen (LGPLv3)
The distribution records of the PySide6, Qt and shiboken6 packages may
also contain the Qt commercial license text (Qt-Commercial). This
project does NOT use that commercial license; it uses Qt for Python and
the Qt components under the GNU LGPL version 3 (LGPL-3.0) option. Ugur
AI's own code is under GPL-3.0-or-later.
- License chosen: Licenses/LGPL-3.0.txt (and Licenses/GPL-3.0.txt, which
  LGPL-3.0 refers to). For the FFmpeg libraries: Licenses/LGPL-2.1.txt.
- Qt Virtual Keyboard is GPLv3/commercial licensed; it is not packaged.
- Source: https://doc.qt.io/qtforpython-6/licenses.html
""",
    "03-Qt-Multimedia-FFmpeg.txt": r"""FFmpeg libraries that ship with Qt Multimedia
Use: Playback and metadata; avcodec-63.dll, avformat-63.dll,
avutil-61.dll, swresample-7.dll, swscale-10.dll.
License: LGPLv2.1 or later; may contain BSD components.
Packaging note: FFmpeg 9.0.2 (n9.0.2), shipped with Qt Multimedia.
Source: https://ffmpeg.org/legal.html
Distribution note: The external ffmpeg.exe is not bundled, but the
libraries that ship with Qt are in the package. The full LGPL-2.1 text
is in Licenses/LGPL-2.1.txt; the corresponding FFmpeg source code must
be offered by the distributor. Codec patents are evaluated separately.
""",
    "04-QtPdf-and-Qt-third-party.txt": r"""QtPdf and Qt third-party components
Use: PDF operations and internal components of Qt modules (such as
PDFium, Abseil, FreeType).
License: Varies by component.
Source: https://doc.qt.io/qt-6/licenses-used-in-qt.html
Distribution note: The notices are put into the package according to the
exact Qt version used and the list of modules/plugins that actually
enter the package. A Qt module that was collected in excess is either
added with its notice or removed from the package.
""",
    "05-Pillow.txt": r"""Pillow 13.0.0 (embedded in the package)
Use: Image reading/writing, GIF frames, EXIF, filters.
License: HPND (MIT-CMU).
Copyright: The Python Imaging Library (PIL) Copyright (c) 1997-2011 by
Secret Labs AB; Copyright (c) 1995-2011 by Fredrik Lundh; Pillow
Copyright (c) Alex Clark and contributors.
Summary of permission: Use, copying, modification and distribution are
free, provided that the copyright notice is kept in all copies; the
software is provided without warranty.
Source: https://python-pillow.org/
Distribution note: The Pillow wheel contains its own imaging libraries.
The license file of the installed package is copied under
Licenses/installed.
""",
    "06-psutil.txt": r"""psutil 7.2.2 (embedded in the package)
Use: Fallback path for disk partitions and process information.
License: BSD 3-Clause.
Source: https://github.com/giampaolo/psutil

""" + _BSD_PSUTIL,
    "07-requests-and-dependencies.txt": r"""requests 2.34.2 and its dependencies (embedded in the package)
Use: HTTP request to the configured server only if the closed cloud
message relay is enabled. It does not run in the default configuration.
Licenses:
- requests 2.34.2: Apache License 2.0. Full text:
  Licenses/Apache-2.0.txt. https://requests.readthedocs.io/
- urllib3 2.8.1: MIT.
- certifi 2026.11.20: Mozilla Public License 2.0 (MPL-2.0). Full text:
  Licenses/MPL-2.0.txt.
- charset-normalizer 3.5.3: MIT.
- idna 3.22: BSD 3-Clause.
Distribution note: Copyright and license notices are preserved; the
license files of the installed packages (including the requests LICENSE
and NOTICE) are copied under Licenses/installed.
""",
    "08-keyring-and-dependencies.txt": r"""keyring 25.7.0 and its dependencies (embedded in the package)
Use: Storing the mail application password and the encrypted database
key in Windows Credential Manager. The password is not written to a
file, to settings or to a log.
License: MIT.
Source: https://github.com/jaraco/keyring
Dependencies: jaraco.classes 3.4.0, jaraco.context 6.1.2,
jaraco.functools 4.6.0 (MIT) and pywin32-ctypes 0.2.3
(BSD 3-Clause).
Distribution note: The license file of every dependency is copied under
Licenses/installed and its notices are preserved.
""",
    "09-SQLite-SQLCipher.txt": r"""SQLite and SQLCipher
SQLite use: Local mail cache (Python sqlite3).
SQLite license: Public domain. https://www.sqlite.org/copyright.html

sqlcipher3 0.5.4 / pysqlcipher3 (optional)
Use: Encrypted mail database option.
License: The Python bindings are under zlib/libpng; the underlying
SQLCipher library is under a BSD-style license, Copyright Zetetic LLC.
Source: https://github.com/coleifer/sqlcipher3
https://www.zetetic.net/sqlcipher/
Distribution note: If the package is not installed, the program does not
silently fall back to unencrypted storage. If it enters the package, its
license files are copied under Licenses/installed.
""",
    "10-WinUtil-MIT.txt": r"""Chris Titus Tech WinUtil 26.12.13
Use: Speed Up PC (for Windows). Not bundled; with the user's approval the
pinned version is downloaded from the official source, its SHA-256 hash
is verified and it is run as administrator. Tweak IDs are taken from the
WinUtil configuration schema.
Source: https://github.com/ChrisTitusTech/winutil
This program is not affiliated with Chris Titus Tech; using WinUtil does
not mean it is endorsed.

""" + _MIT_WINUTIL,
    "11-Rufus.txt": r"""Rufus 4.9
Use: Prepare Format USB (writing a bootable USB for a Windows 11 ISO).
Not bundled; the pinned version is downloaded from the official source
and is not used if its Authenticode signature (Akeo Consulting) cannot
be verified.
License: GNU GPL v3 or later.
Source: https://github.com/pbatard/rufus
Distribution note: Rufus is run as a separate program and is not
distributed with this program. If it is distributed together, the GPL
terms (including the offer of source code) must be fulfilled separately.
""",
    "12-Converter-external-tools.txt": r"""Converter external tools (not bundled)

FFmpeg program (ffmpeg.exe): Audio/video conversion. The program
installed by the user is run; the Gyan build installed with winget is
GPL. FFmpeg in general contains LGPLv2.1+ and optional GPL parts.
https://ffmpeg.org/legal.html

LibreOffice (soffice): Office documents. MPLv2.
https://www.libreoffice.org/licenses/

Calibre (ebook-convert): E-book conversion, DRM is not removed. GPLv3.
https://calibre-ebook.com/about

7-Zip (7z): Writing 7z, opening 7z/rar. LGPL; the RAR extraction code
is also subject to the unRAR restriction. Creating RAR is allowed only
with RARLAB software or a license; this program does not create RAR.
https://www.7-zip.org/license.txt

Common rule: These tools are not distributed with this program. If the
user wants, they install them on their own computer with winget or
download them from the official page. Before installation a separate
approval window showing the tool's license link opens. The
--accept-package-agreements and --accept-source-agreements flags are
used only if the user accepts in this window; if not accepted, the
installation does not start.
Installation command summary: winget install --id <package id> -e
IDs: Gyan.FFmpeg, TheDocumentFoundation.LibreOffice,
calibre.calibre, 7zip.7zip.
""",
    "13-Open-Meteo-and-GeoNames.txt": r"""Open-Meteo and location data
Use: Weather forecast and location search.
Data license: Attribution 4.0 International (CC BY 4.0).
The required attribution stays visible where the data is shown:
Weather data by Open-Meteo.com (adapted) · CC BY 4.0
https://open-meteo.com/ · https://creativecommons.org/licenses/by/4.0/
Terms: https://open-meteo.com/en/licence and
https://open-meteo.com/en/terms
Note: The free endpoints are for non-commercial use; before commercial
distribution a suitable plan and the current terms are checked. The
source of the location search data may include GeoNames (CC BY); the
attribution chain is preserved and changes are indicated.
""",
    "14-Windows-system-components.txt": r"""Windows system components and driver pages
Use: Updates with winget, system information and running as
administrator with PowerShell, Windows Credential Manager, links to the
official NVIDIA, AMD and Intel driver download pages.
Note: These are components of the operating system or of the relevant
provider; they are not bundled and not distributed with this program.
The names are used only descriptively, logos are not used.
The winget bulk update does not start when the card is clicked; first
the update list and an approval window are shown, then a visible
console opens without agreement-acceptance flags. If an agreement is
asked, the user decides in the console.
Windows is a trademark of Microsoft; PC Tools is not affiliated with
Microsoft and is not endorsed by Microsoft. This program is not
affiliated with the relevant companies either.
""",
    "15-Fonts-icons-and-images.txt": r"""Fonts, icons and images
- No font file is distributed; the Windows system font (Segoe UI, or
  Arial if missing) and the operating system's emoji font are used.
- Application icons and the pointer cursor are drawn in code with
  QPainter; no external icon set and no base64-embedded image is used.
- The application icon file (assets/ugur_ai.ico, assets/ugur_ai.png) is
  generated by tools/make_icon.py from geometric shapes; it contains no
  external image.
- Wallpapers are generated in code and carry their own names.
- The user's photos, music, videos and stream addresses are the user's
  own content; the rights and responsibility belong to the user.
Detailed record: ASSET_SOURCES.en.md (in the root of the Ugur AI folder).
""",
    "16-File-formats-and-codecs.txt": r"""File formats and codecs
Writing extension names is descriptive use. A format being free to open
does not mean the codec is patent-free.

Images: PNG, JPG/JPEG/JFIF, GIF, WebP, AVIF, SVG, BMP/DIB, ICO,
PPM/PGM/PBM, XBM/XPM, TGA, TIFF are open or their patents have expired.
HEIC/HEIF, JP2/J2K, DDS, PSD are read only if supported.

Audio/video: FLAC, OGG/OGA, OPUS, OGV, WEBM, MKV/MKA, WAV, AIFF, MIDI,
WavPack are open; the MP3 patent program ended in 2017. H.264, HEVC and
AAC in MP4, M4A, M4V, MOV, 3GP, MPG, TS containers may be subject to
patent pools. Closed formats are read only as sources with the user's
FFmpeg; no codec is distributed.

Documents: PDF is the ISO 32000 standard and a free license has been
given for the necessary patents. DOCX/XLSX/PPTX are the Office Open XML
standard; together with DOC/XLS/PPT they are covered by the Microsoft
Open Specification Promise. ODT/ODS/ODP are the OpenDocument standard.
PAGES, NUMBERS and KEY are closed formats; they are read only if the
user's LibreOffice supports them, never written.

E-books/archives: EPUB and FB2 are open, CBZ is ZIP-based. MOBI, AZW and
AZW3 are closed formats; conversion is done with the user's Calibre and
DRM is not removed. ZIP, TAR, GZ, BZ2, XZ are open. For 7Z and RAR see
12-Converter-external-tools.txt.

Text/data: Plain text or open standards; the copyright in the content
belongs to its owner.
""",
    "17-Trademarks-and-overall-look.txt": r"""Trademarks and overall look

Independence: Ugur AI is an independent project. It is not affiliated
with the owners of phone, operating system or application platform
trademarks, or with the other companies named in these documents, and is
not supported or endorsed by them. All trademarks belong to their
owners. Third-party names are used only descriptively: to indicate the
file format that is opened, the external tool that is run or the service
that is contacted.
Windows is a trademark of Microsoft; PC Tools is not affiliated with
Microsoft, and the name Windows is used only descriptively in the form
"for Windows".
Meta AI is a product of Meta Platforms, Inc. It is named here only to
disclose that it was used to help create this program; Meta Platforms,
Inc. is not affiliated with this program and does not endorse it.

Promotion rule:
- In the README, release notes and promotion no comparison is made with
  another phone, operating system or platform.
- In screenshots no logos of other brands (including the Windows/window
  logo), badges or marketing language giving the impression of another
  product are used; the Ugur AI name stays visible.

Overall look rule:
The phone frame, home screen, bottom shortcut bar, status bar,
home-return line and application icons can each be functional elements;
the risk comes from the overall look reminding people of a specific
product. For this reason the distinctive differences are kept and
increased:
- Icons drawn in code and adapted to the wallpaper tone.
- Wallpapers generated in code that carry their own names.
- The top drag pill and the Ugur AI signature at the bottom.
- Turkish application names and an application set specific to this
  project (Converter, Entertainment, PC Tools and so on).
- Behavior specific to this project in measurements and animations.

This document is a record and a working rule; it does not remove visual
similarity by itself. If the overall look gets too close to a product,
the solution is not a document but increasing the design difference.
""",
    "18-Ugur-AI-own-license.txt": r"""Ugur AI - own code
Version: 1.0.0
Copyright: Copyright (c) 2026 Uğur ERGÜN
License: GNU General Public License version 3 or later
(SPDX: GPL-3.0-or-later). Full text: the LICENSE file.
Source code: The GitHub repository where the program is published.
Creation: Created by Uğur ERGÜN together with Meta AI (an AI assistant by
Meta Platforms, Inc.) in a kind of joint effort; a large part of the code
was produced with Meta AI's help. Meta Platforms, Inc. is not affiliated
with this project and does not support it. The copyright status of AI
output varies by country; the license is granted to the extent of the
rights held by Uğur ERGÜN.
Distribution note:
- Under GPL-3.0-or-later, the person distributing binary copies of the
  Program provides the complete corresponding source code on the same
  release page or makes a written offer.
- The application icon was drawn originally for this project; it
  contains no external icon set, stock image or brand logo.
- Third-party components are outside the scope of this license; they are
  subject to their own licenses (see THIRD_PARTY_NOTICES).
""",
}

# ---------------------------------------------------------------------------
# COPYRIGHT.md (English) and TELIF.tr.md / LISANS.tr.md (Turkish)
# ---------------------------------------------------------------------------

COPYRIGHT_EN = r"""# Copyright and Credits

Ugur AI
Version 1.0.0 · Document version __LEGAL_DOCS_VERSION__

Turkish version: `TELIF.tr.md`

## Copyright

Copyright (c) 2026 Uğur ERGÜN. All rights not granted below are reserved
to the extent the law allows.

## License of the program

Ugur AI's own source code and documents are licensed under the
**GNU General Public License, version 3 or (at your option) any later
version** (SPDX: `GPL-3.0-or-later`). The full, authoritative text is in
the [LICENSE](LICENSE) file. A short Turkish information note is in
[LISANS.tr.md](LISANS.tr.md); if the two ever differ, the English GPL
text is the one that applies.

In short, you may use, study, share and modify the program, and you may
distribute modified or unmodified copies, as long as you pass on the
same freedoms under the same license, keep the copyright and license
notices and make the corresponding source code available. The program
comes with **no warranty**; see sections 15 and 16 of the GPL.

Third-party components are not covered by this license; each is subject
to its own license. See [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES) and
the `Licenses` folder.

## How the program was made (AI assistance)

Ugur AI was created by **Uğur ERGÜN** together with **Meta AI**, an AI
assistant by Meta Platforms, Inc. It can fairly be called a joint effort:
a large part of the code, interface texts and documents was produced
with Meta AI's help, while Uğur ERGÜN directed the project, made the
design and selection decisions, tested the result and decided what to
publish. Some later edits and documentation work also used other AI
coding assistants.

Please note:

- Meta AI is a product of Meta Platforms, Inc. Meta Platforms, Inc. is
  **not affiliated** with this project and does **not support or endorse**
  it. The name Meta AI is used only to disclose how the program was made.
- The legal status of copyright in AI-assisted or AI-generated output is
  unsettled and differs between countries. The license above is granted
  by Uğur ERGÜN to the extent of the rights he holds. No one is promised
  more rights than the author actually has.
- The terms of the AI services that were used may contain rules about
  the use of their output; the author is responsible for checking them.

## Third-party notices

The program uses open-source components such as Python, PySide6/Qt,
Pillow, psutil, keyring and requests, and may run external tools that the
user installs, such as FFmpeg, LibreOffice, Calibre and 7-Zip. Weather
data comes from Open-Meteo (CC BY 4.0): *Weather data by Open-Meteo.com
(adapted) · CC BY 4.0*. All names and trademarks belong to their owners
and are used only descriptively; Ugur AI is an independent project and is
not affiliated with, supported or endorsed by any of them.

## Contact and source

Author's GitHub page: https://github.com/ugurergun97
"""

COPYRIGHT_TR = r"""# Telif ve Katkılar

Ugur AI
Sürüm 1.0.0 · Belge sürümü __LEGAL_DOCS_VERSION__

İngilizce sürüm: `COPYRIGHT.md`

## Telif hakkı

Copyright (c) 2026 Uğur ERGÜN. Aşağıda açıkça verilmeyen bütün haklar,
hukukun izin verdiği ölçüde saklıdır.

## Programın lisansı

Ugur AI'ın kendi kaynak kodu ve belgeleri **GNU Genel Kamu Lisansı,
sürüm 3 veya (tercihinize bağlı olarak) sonraki herhangi bir sürüm**
altında lisanslanmıştır (SPDX: `GPL-3.0-or-later`). Geçerli ve tam metin
[LICENSE](LICENSE) dosyasındadır (İngilizce). Kısa bir Türkçe bilgi notu
[LISANS.tr.md](LISANS.tr.md) dosyasındadır; ikisi arasında fark çıkarsa
İngilizce GPL metni geçerlidir.

Kısaca: Programı kullanabilir, inceleyebilir, paylaşabilir ve
değiştirebilirsiniz; değiştirilmiş veya değiştirilmemiş kopyaları, aynı
özgürlükleri aynı lisansla aktarmak, telif ve lisans bildirimlerini
korumak ve karşılık gelen kaynak kodunu sunmak şartıyla dağıtabilirsiniz.
Program **hiçbir garanti olmadan** sunulur; GPL'nin 15. ve 16. maddelerine
bakın.

Üçüncü taraf bileşenler bu lisansın kapsamında değildir; her biri kendi
lisansına tabidir. Bkz. [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES) ve
`Licenses` klasörü.

## Programın yapım şekli (yapay zekâ desteği)

Ugur AI, **Uğur ERGÜN** tarafından, Meta Platforms, Inc.'in yapay zekâ
asistanı **Meta AI** ile birlikte oluşturulmuştur. Bir nevi ortak çalışma
denebilir: kodun, arayüz metinlerinin ve belgelerin önemli bir bölümü
Meta AI'ın yardımıyla üretilmiş; Uğur ERGÜN projeyi yönlendirmiş,
tasarım ve seçim kararlarını vermiş, sonucu denemiş ve neyin
yayımlanacağına karar vermiştir. Sonraki bazı düzenleme ve belge
çalışmalarında başka yapay zekâ kodlama asistanlarından da
yararlanılmıştır.

Lütfen dikkat:

- Meta AI, Meta Platforms, Inc.'in bir ürünüdür. Meta Platforms, Inc.
  bu projeyle **bağlantılı değildir**; projeyi **desteklemez ve
  onaylamaz**. Meta AI adı yalnızca programın nasıl yapıldığını açıklamak
  için kullanılır.
- Yapay zekâ destekli veya yapay zekâ ürünü çıktılarda telif hakkının
  hukuki durumu belirsizdir ve ülkelere göre değişir. Yukarıdaki lisans,
  Uğur ERGÜN'ün sahip olduğu haklar ölçüsünde verilir. Kimseye, yazarın
  gerçekte sahip olduğundan fazla hak vaat edilmez.
- Kullanılan yapay zekâ hizmetlerinin şartları, çıktıların kullanımına
  dair kurallar içerebilir; bunları denetlemek yazarın sorumluluğundadır.

## Üçüncü taraf bildirimleri

Program; Python, PySide6/Qt, Pillow, psutil, keyring ve requests gibi
açık kaynaklı bileşenler kullanır ve kullanıcının kurduğu FFmpeg,
LibreOffice, Calibre ve 7-Zip gibi harici araçları çalıştırabilir. Hava
durumu verisi Open-Meteo'dan gelir (CC BY 4.0): *Weather data by
Open-Meteo.com (adapted) · CC BY 4.0*. Bütün adlar ve markalar
sahiplerine aittir ve yalnızca tanımlayıcı amaçla kullanılır; Ugur AI
bağımsız bir projedir ve bunlardan hiçbiriyle bağlantılı değildir,
hiçbiri tarafından desteklenmez veya onaylanmaz.

## İletişim ve kaynak

Yazarın GitHub sayfası: https://github.com/ugurergun97
"""

LISANS_TR = r"""# Lisans (Türkçe bilgi notu)

Ugur AI — Copyright (c) 2026 Uğur ERGÜN
Belge sürümü __LEGAL_DOCS_VERSION__

> **Önemli:** Bu dosya yalnızca bilgi içindir ve GPL'nin resmî veya
> hukuken geçerli bir çevirisi değildir. Geçerli lisans metni, bu depodaki
> `LICENSE` dosyasında bulunan İngilizce **GNU Genel Kamu Lisansı sürüm 3**
> (GNU General Public License, version 3) metnidir. Farklılık olursa
> İngilizce metin esas alınır. Free Software Foundation, GPL'nin resmî
> olmayan çevirilerini hukuken geçerli saymaz.

## Özet

Ugur AI, **GPL-3.0-or-later** (GNU GPL sürüm 3 veya sonraki sürümler)
altında lisanslanmıştır. Bu lisans size şu özgürlükleri verir:

1. Programı herhangi bir amaçla çalıştırma.
2. Kaynak kodunu inceleme ve ihtiyaçlarınıza göre değiştirme.
3. Kopyaları paylaşma.
4. Değiştirilmiş sürümlerinizi paylaşma.

Şartlar (özet; bağlayıcı olan İngilizce metindir):

- Programı veya türevlerini dağıtırsanız, aynı lisansı (GPL-3.0 veya
  sonrası) uygulamanız ve alıcılara karşılık gelen **kaynak kodunu**
  sunmanız gerekir.
- Telif hakkı ve lisans bildirimlerini korumalısınız.
- Değişiklik yaptıysanız bunu belirtmelisiniz.
- Program **hiçbir garanti olmaksızın** "olduğu gibi" sunulur (GPL
  madde 15 ve 16).

## Telif ve yapım

Copyright (c) 2026 Uğur ERGÜN. Program, Meta AI (Meta Platforms, Inc.'in
yapay zekâ asistanı) ile birlikte oluşturulmuştur; ayrıntı için
[TELIF.tr.md](TELIF.tr.md) dosyasına bakın. Meta Platforms, Inc. bu
projeyle bağlantılı değildir ve projeyi desteklemez.

## Üçüncü taraf bileşenler

Üçüncü taraf bileşenler bu lisansın kapsamında değildir; kendi
lisanslarına tabidir. Bkz. `THIRD_PARTY_NOTICES`, `Licenses/` klasörü.

## GPL metni

- Tam İngilizce metin: [LICENSE](LICENSE)
- Resmî kaynak: https://www.gnu.org/licenses/gpl-3.0.html
- Resmî olmayan çeviriler hakkında: https://www.gnu.org/licenses/translations.html
"""
