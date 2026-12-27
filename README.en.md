# Ugur AI

Version: 1.0.0
Document version: 2026.12.27-4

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
