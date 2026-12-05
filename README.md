# Magpie Catalog

A hand-picked list of **240 PS5 payloads and emulators**, each with a description and a category. [Magpie](https://github.com/astkxfour/magpie) shows it on its **Repositories** tab, and any app that reads the PS5 Payload Manager catalogue format can use it too:

```
https://raw.githubusercontent.com/astkxfour/magpie-catalog/main/payloads.json
```

Every payload here publishes its `.elf` (or `.bin`) as a release on GitHub, Codeberg or a Gitea/Forgejo server. Most emulators are homebrew apps rather than payloads: their entry points to the release's `.zip` of the app, which you install the way the project's page describes. A GitHub Action looks up each one's newest release **every 6 hours** and updates `payloads.json` with its version, download link, SHA-256 and release date, so the list never needs to be edited just because a payload was updated.

## Categories

| Category | Payloads | What's in it |
| --- | ---: | --- |
| **Jailbreak & HEN** | 10 | kernel patches and homebrew enablers loaded after the jailbreak (kstuff, etaHEN …) |
| **Loaders & Managers** | 12 | ELF loaders, autoloaders and payload managers |
| **Game Tools** | 43 | mounting backups, game updates and patches, FPS unlocks, cheats, saves and play time |
| **Files & Transfers** | 26 | FTP and file managers, network shares, package installers and downloaders |
| **Network & Remote** | 19 | remote access, Remote Play and streaming, DNS, smart-home and Discord |
| **Controllers** | 12 | other controllers, keyboards and mice as a DualSense |
| **Audio & Bluetooth** | 14 | Bluetooth headphones and speakers, audio streaming and music services |
| **Media & Apps** | 11 | video players, media servers, browsers and YouTube add-ons |
| **Emulators** | 43 | consoles, arcade and computers: PS1, PS2, PSP, Xbox, Nintendo, Sega, retro and PC game launchers |
| **Linux & Android** | 5 | Linux loaders and flashers, and Android |
| **Customisation** | 18 | themes, wallpapers, home screen tweaks, overlays and language |
| **System & Maintenance** | 20 | fans and temperatures, cleanup, backups, power and diagnostics |
| **Developer Tools** | 7 | debuggers, logs and system information |

## How it works

| File | What it is |
| --- | --- |
| `sources.json` | The list itself: where each payload lives, its name, category and description. This is the file to edit. |
| `build.py` | Looks up each payload's newest release and writes `payloads.json`. Python 3, nothing to install. |
| `payloads.json` | What apps read. Made by `build.py`; don't edit it by hand. |
| `.github/workflows/update.yml` | Runs `build.py` every 6 hours and whenever `sources.json` changes. |

An entry in `sources.json`:

```json
{
  "source": "https://github.com/owner/repo",
  "name": "Display name",
  "category": "Game Tools",
  "description": "One or two sentences on what it does.",
  "asset": "^optional-regex\\.elf$",
  "zip": true
}
```

`zip` is for homebrew apps released as a `.zip` (most emulators): the entry then points to the zip. `asset` is only needed when a release has several payload files. Without it, `build.py` takes the `.elf` that is clearly the PS5 payload, skipping PS4 builds and files whose names say stop, uninstall, debug, test and so on. Full releases are preferred; a pre-release is used only when there's nothing else.

To try a change locally: `GITHUB_TOKEN=$(gh auth token) python3 build.py`

## Adding a payload

Open an issue or a pull request with its repository. To be listed, a payload has to:

- run on a jailbroken PS5 and publish its payload file (or, for an app, its `.zip`) as a release,
- be the original project (not a mirror or a re-upload), and still be maintained (not archived).

## The payloads

### Jailbreak & HEN

- [**AutoKstuff**](https://github.com/sunnyqeen/autokstuff) – Pauses kstuff automatically while homebrew games run, and turns it back on afterwards.
- [**etaHEN**](https://github.com/etaHEN/etaHEN) – All-in-one homebrew enabler: jailbreak, kstuff, a toolbox in the console's settings, plugin support, FTP and debug features in one payload.
- [**etaHEN 11.00–13.60**](https://github.com/GronedWaffel/etahen-11.00-13.60) – Unofficial port of etaHEN 2.5B for firmware 11.00 to 13.60, with the Toolbox, plugins and FPS options.
- [**kstuff-lite**](https://github.com/EchoStretch/kstuff-lite) – Kernel patches that let the PS5 run fake-signed (homebrew) apps and games. The lightweight kstuff most setups load right after the jailbreak.
- [**kstuff-lite (drakmor)**](https://github.com/drakmor/kstuff-lite) – drakmor's branch of kstuff-lite, often carrying test builds and firmware fixes before they reach the main version.
- [**kstuff-ng**](https://github.com/EchoStretch/kstuff-ng) – Next-generation kstuff: kernel patches for running homebrew and backups, with newer firmware support and fixes.
- [**Lapy JB Daemon**](https://github.com/itsPLK/PS5-Lapy-JB-Daemon) – Jailbreak-on-demand daemon that answers homebrew the way etaHEN does, so apps that need it work without etaHEN. Firmware 3.00–12.00.
- [**OnionHEN**](https://github.com/aydencharles/onionHEN) – A homebrew enabler for jailbroken PS5s, an alternative to etaHEN.
- [**Permission Broker**](https://github.com/RastaFairy/PS5-Permission-Broker) – Resident payload that grants elevated rights to plugins written for etaHEN/OnionHEN, from one central place.
- [**PIZZA HEN**](https://github.com/Michele-M-Media/PIZZA-HEN) – Experimental all-in-one homebrew environment with its own Toolbox.

### Loaders & Managers

- [**AutoInject**](https://github.com/MiyukyShiro/AutoInject) – Loads your payloads and open-source mod menus into each game as it starts, with a boot manager. Web UI in English and German.
- [**ChronicInjector**](https://github.com/StonedModder/ChronicInjector) – Loads a .sprx plugin into a game that's running.
- [**ChronicLoader**](https://github.com/StonedModder/ChronicLoader-PS5-Payload) – Keeps your payloads updated and manages the autoload.txt list on the console.
- [**ELF Launcher**](https://github.com/X-F1REBALL-X/elf-launcher) – Starts ELF payloads from a home screen tile or the browser.
- [**elfldr**](https://github.com/ps5-payload-dev/elfldr) – The ELF loader most PS5 payloads are sent to: listens on port 9021 and starts any payload it receives.
- [**Magpie**](https://github.com/astkxfour/magpie) – Payload manager: watches GitHub releases and download links, keeps your payloads up to date, loads them at boot from ordered autoload lists, and shows what's running. Web UI on port 8890.
- [**ProsperoMgr**](https://github.com/notmaj0r/ProsperoMgr) – All-in-one manager for the console: payloads, games, files and system tools in one web UI.
- [**PS5 Console**](https://github.com/JunLeB/PS5Console) – One control centre for game mounting, saves, USB controllers, FTP, fan control and ELF management (Chinese UI).
- [**PS5 Payload Manager**](https://github.com/itsPLK/ps5-payload-manager) – Web dashboard for importing payloads, starting them and loading a list automatically at startup.
- [**Restart Dashboard**](https://github.com/gangouskhan/ps5-restart-dashboard) – A small recovery dashboard to restart a stuck PS5 Payload Manager remotely.
- [**VoX Launcher**](https://github.com/VoxDon3/vox-launcher) – Payload launcher with a web UI.
- [**WebKit Autoloader**](https://github.com/itsPLK/ps5-webkit-autoloader) – Jailbreaks the console from its web browser and loads the payloads listed in autoload.txt, automatically, from a home screen icon.

### Game Tools

- [**007 First Light Online**](https://theghostonline.dev/theghostonline/007-first-light-ps5) – Runs the online backend for 007 First Light inside the payload, so its online features work without a PC.
- [**APR Emu Updater**](https://github.com/tsuramatsu1/apr-emu-updater) – Keeps APR Emu up to date in the titles that use it, from a web page on the console.
- [**BackPork**](https://github.com/BestPig/BackPork) – Mounts a game's own fakelib folder over its system libraries when it launches, so sideloaded libraries work.
- [**Blackwire**](https://github.com/XXD3V3L0P3RXX/BlackwireSMB) – Runs games stored on a PC network share (SMB), keeping only the startup files on the console.
- [**CheatRunner**](https://github.com/notmaj0r/CheatRunner) – Cheats and patches for games, managed from a web page.
- [**CheatSpecter**](https://github.com/TiagoVal97/cheatspecter) – Live memory tool in the browser: find values, make cheats and see how it's done.
- [**DaVinci Core**](https://github.com/B4ckd0orl/davinci-core) – Game library hub: FPKG engine, installs from external discs, and live diagnostics (Spanish UI).
- [**fps60**](https://github.com/eladharels/ps5-60FPS) – Finds installed PS4 and PS5 games with a known 60 FPS patch and lets you switch it on per game; game files are never changed.
- [**Game Library Manager**](https://github.com/leedsy90/game-library-manager-ps5) – Finds, moves, extracts and fixes games for ShadowMountPlus, from a phone-friendly web page.
- [**Game Library Renamer**](https://github.com/pristmc-code/ps5-glibren-releases) – Renames games in your library. Updates itself.
- [**Game Updater**](https://theghostonline.dev/theghostonline/ps5-game-updater) – Updates installed games to their newest official version on the console, applying a backport when an update needs newer firmware.
- [**Garlic Save Manager**](https://git.etawen.dev/earthonion/garlic-savemgr) – Save manager: back up, restore and move game saves between profiles.
- [**GTA VI True 1440p**](https://github.com/thegl0w/gta6-true-1440p) – Native 2560×1440 rendering for GTA VI.
- [**k-inj**](https://github.com/mcboing/k-inj) – Mounts per-game fake library kits when a game launches, with a web page to build and test them.
- [**Kraken Mount**](https://github.com/quer3q/kraken-mount) – A small, simple game mounter.
- [**Kylin Core**](https://github.com/aydencharles/kylin-core-release) – Cheat loader and live game modifier.
- [**LPZ Framegen**](https://github.com/Lilpez/LPZ-Framegen) – Frame generation that takes one specific title (PPSA38500) from 30 to 60 FPS.
- [**LZ4 Compression**](https://theghostonline.dev/theghostonline/ps5-lz4-compression) – Shrinks games on the console with LZ4 packs and .ffpfsc compression.
- [**MaxPack**](https://github.com/DeLFuS77/maxpack-ps5) – Mounts, installs and plays your games, including .p5z packs played as they are without unpacking.
- [**NeoEnabler**](https://github.com/gasb07/NeoEnabler) – Lets PS4 games without PS4 Pro support take PS Patch System patches that unlock higher resolutions.
- [**NoUpdate**](https://github.com/zerodayofficial/NoUpdate) – Removes the "Update Required" block that stops installed games from launching, for your whole library at once.
- [**Omega Dashboard**](https://github.com/TheCriicom/omega-dashboard) – Open-source replacement home screen with a homebrew store, music and radio, phone remote and party chat.
- [**OpenPSApp**](https://github.com/marcelorsdd/OpenPSApp) – Trophy and play-time tracker in the style of the PlayStation App, with a Media-tab tile and a phone view.
- [**PatchDL**](https://github.com/knutwurst/ps5-patchdl) – Finds the newest official update for every installed PS5 and PS4 game, downloads it with resume and installs it. Web UI and a home screen tile.
- [**PKG Mutant Shop**](https://github.com/XavyProd-Git/pkg-mutant-shop) – Homebrew package manager and store front-end, usable from the console, a PC or a phone.
- [**PlayTime**](https://github.com/ghost1372/PlayTime) – Web page listing every installed game with how long you've played it, and lets you change the time.
- [**Playtime Tracker**](https://github.com/gowithme-club/ps5-playtime-tracker) – Tracks play time and trophies for PS5 and PS4 games and syncs them to a gowithme.club profile, no PSN needed.
- [**PS Patch System**](https://github.com/illusionyy/ps-patch-system) – Patching system for PS4 and PS5 apps: loads patch bundles into games as they start.
- [**ps4mount**](https://github.com/gasb07/ps4mount) – Mounts PS4 PKG games straight from a USB drive, without installing them to internal storage.
- [**PS5 App Dumper**](https://github.com/EchoStretch/ps5-app-dumper) – Dumps an installed game or app to a USB drive, driven from a web page.
- [**PS5 Dump Forge**](https://github.com/quer3q/ps5-dump-forge) – Toolkit for working with game dumps, which also runs on the PS5 itself.
- [**PS5 Game Compressor**](https://github.com/juma-sayeh/PS5-Game-Compressor) – Compresses, unpacks, checks and repairs games mounted with ShadowMountPlus, on the console.
- [**PS5 Memcard**](https://github.com/heydemoura/ps5-memcard) – Mirrors every save to a USB drive and imports them into any profile from a web page.
- [**PS5Save**](https://github.com/heni0xyz/PS5Save) – Backs up game saves to a USB drive.
- [**PSCloud**](https://github.com/bc160201983/ps5-cloud-save) – Backs up, shares and syncs game saves from any browser.
- [**RDR2 60 FPS**](https://github.com/armanate/rdr2-60fps-runtime-patcher) – Unlocks 60 FPS in Red Dead Redemption 2 (PS4 version 1.32).
- [**RecompStore**](https://github.com/elripalda/RecompStore) – Free homebrew app store that installs and updates recompiled game ports, emulators and apps (bring your own disc).
- [**ShadowMountPlus**](https://github.com/drakmor/ShadowMountPlus) – Runs in the background and mounts your game backups automatically from internal or external storage (UFS, exFAT, PFS and compressed containers).
- [**SMPlusGui**](https://github.com/KarnerF/SMPlusGui) – Web page for changing ShadowMountPlus's settings.
- [**Trophy Share**](https://github.com/heydemoura/ps5-trophy-share) – Puts your trophies on a public web page.
- [**Update Blocker**](https://github.com/neokuze/ps5_update_blocker) – The update blocker from etaHEN as a standalone payload, for use without etaHEN.
- [**Vice Suite (GTA VI)**](https://github.com/voidgrain/vice-suite) – Story-mode mod menu for GTA VI with vehicles, world tools and visual fixes.
- [**ViceTuner (GTA VI)**](https://github.com/HSgod/ps5-fpsunlocker-gta6) – Frame rate unlock, frame generation and extra options for GTA VI.

### Files & Transfers

- [**aria2**](https://github.com/owendswang/ps5-aria2) – The aria2 download utility (HTTP, FTP, BitTorrent) running on the console.
- [**BDclone**](https://github.com/TheRadziu/PS5-BDclone) – Backs up your Blu-ray movies.
- [**BFpilot**](https://github.com/ItsBlurf/BFpilot) – Light file manager in the browser.
- [**Direct Package Installer**](https://github.com/MaxMilu/ps5-direct-package-installer) – Installs PS4 PKG files sent from a PC; the installer from etaHEN as its own payload.
- [**Download Manager**](https://github.com/Techsociology/ps5_download_manager) – Download manager in the browser with queues, resume, multiple connections and a link grabber.
- [**FileDen**](https://github.com/realLesiedd/FileDen) – File manager with copy, move, ZIP/7z/RAR, game icons and a web UI; system files are protected.
- [**ftpsrv**](https://github.com/ps5-payload-dev/ftpsrv) – FTP server on port 2121 for copying files to and from the console.
- [**ftpsrv StreamExtract**](https://github.com/RuiNelson/ftpsrv-streamextract) – ftpsrv with archives unpacked as they're uploaded.
- [**NZB Downloader**](https://github.com/lchmagKekse/PS5-NZB-Downloader) – Turns the console into a Usenet (NZB) downloader.
- [**Package Receiver**](https://github.com/AldySan/ps5-package-receiver-elf) – Installs PKG files and receives file copies over your home network.
- [**PKG Manager**](https://github.com/itsPLK/ps5-pkg-manager) – Browses and installs packages from internal storage, USB drives, discs and SMB shares.
- [**PKG Sender**](https://github.com/Loopayeh/pkg-sender) – Installs PS4/PS5 packages over the network: pick games on a PC, it finds the console and queues them.
- [**pkgSnag**](https://github.com/astkxfour/pkgSnag) – Downloads files from the internet straight onto the PS5, with a queue, pause/resume and retries. Handles captcha sites through the console's browser, plus Gofile and 1fichier. Web UI on port 8892.
- [**PS5 File Explorer**](https://github.com/juma-sayeh/PS5-File-Explorer) – File explorer in the browser.
- [**PS5 Suite**](https://github.com/manos555555/PS5-Suite) – All-in-one manager with fast parallel transfers, game mounting, saves, system monitor, PKG installs and fan tools, with desktop and Android apps.
- [**ps5-smbd**](https://github.com/Marice/ps5-smbd) – Shares the console's /data and /mnt as Windows (SMB) network shares.
- [**ps5dl**](https://github.com/kursadrrr/ps5dl) – Multi-connection HTTP/HTTPS downloader with a built-in PKG installer.
- [**ps5upload**](https://github.com/phantomptr/ps5upload) – Sends games, apps and homebrew to the console and manages it from a computer, phone or browser.
- [**Quark Downloader**](https://github.com/zhengyuechushi/quark-dl-native) – Logs in to Quark cloud drive by QR code and downloads files in bulk (Chinese UI).
- [**RommPS**](https://github.com/s0liton/RommPS) – Client for a RomM server: download games and sync saves both ways, with profiles for each emulator.
- [**Transmission**](https://github.com/freefelt/Transmission-PS5) – The Transmission BitTorrent client.
- [**UnRAR**](https://github.com/bizkut/unrar-ps5) – Extracts RAR archives on the console.
- [**Web File Manager**](https://github.com/owendswang/ps5-web-file-manager) – File manager with a web UI: browse, copy, move, upload and unpack.
- [**WFM 7-Zip Helper**](https://github.com/owendswang/wfm-7zip-helper) – 7-Zip extraction helper for Web File Manager.
- [**zftpd**](https://github.com/seregonwar/zftpd) – Fast zero-copy FTP (and optional HTTP) server.
- [**ZIP Watcher**](https://github.com/Yahballon/PS5_ZIP_WATCHER_SOURCE) – Watches a USB folder for ZIP archives and installs homebrew updates from them.

### Network & Remote

- [**AirPlay Receiver**](https://github.com/rodri0x/ps5-airplay) – Mirror an iPhone, iPad or Mac screen to the TV through the console, with sound.
- [**AirPSX**](https://github.com/barisyild/airpsx) – AirDroid-style web desktop for managing the console: files, apps and system.
- [**BetterLAN**](https://github.com/ItsJokerZz/BetterLAN-Client) – System Link (LAN play) over the internet.
- [**Discord RPC**](https://github.com/azurejelly/ps5-discord-rpc) – Shows what you're playing on your Discord profile.
- [**Discord RPC (standalone)**](https://github.com/percdotdev/ps5-discord-rpc) – Standalone payload that shows the running game on your Discord profile.
- [**Home Assistant**](https://github.com/Phynix88/ps5-hass-payload) – Connects the console to Home Assistant: state, apps, launching, play time, notifications and power control.
- [**Home Assistant (MQTT)**](https://github.com/Marice/ps5-homeassistant) – Makes the console a Home Assistant device over MQTT: temperatures, power, FPS, the game, and notifications on the TV.
- [**Hue Ambient**](https://github.com/marioRelajao/ps5-hue-ambient) – Philips Hue ambient lighting from the console's screen, no PC or sync box.
- [**nanoDNS**](https://github.com/drakmor/nanoDNS) – Small DNS proxy on the console, for blocking update and telemetry servers.
- [**nanoDNS Encore**](https://github.com/niakw/nanoDNS-Encore) – Hardened nanoDNS alternative for 13.60 with a large built-in rule set and DNS failover.
- [**Orbit Play**](https://github.com/saawant12/orbit-play-ps5) – Remote Play on Mac, Windows and Linux without signing in to PSN, at home or away.
- [**PlayBridge**](https://github.com/ramalhoboss/PlayBridge) – Streams your PS5 games, video and audio to a Windows PC at up to 4K.
- [**PS5 Exporter**](https://github.com/Marice/ps5-exporter) – Prometheus metrics: temperatures, uptime, storage and ShadowMountPlus state.
- [**PS5 Web Stream**](https://github.com/heydemoura/ps5-web-stream) – Encodes the HDMI picture and sound with the hardware encoder and streams it over RTMP, with a web preview.
- [**Remote Play Unlock**](https://github.com/earthonion/remoteplay_unlock) – Lets Remote Play stream games and scenes that normally block it.
- [**shsrv**](https://github.com/ps5-payload-dev/shsrv) – Telnet-style shell server on port 2323.
- [**Tailscale**](https://github.com/holdmysocks/ps5-tailscale) – Puts the console on your Tailscale network, for Remote Play and streaming from anywhere.
- [**websrv**](https://github.com/ps5-payload-dev/websrv) – Web server on port 8080 that serves the console's files and hosts homebrew web apps.
- [**zsshd**](https://github.com/jinxcase000/zsshd) – Small SSH server with a root shell, built-in commands and scripting.

### Controllers

- [**AnyController**](https://github.com/BallerIsLeet/AnyController) – Switch Pro and Xbox/XInput controllers as a virtual DualSense.
- [**AnyPad**](https://codeberg.org/elmonomalva0/any-pad-ps5) – Play with controllers other than the DualSense.
- [**DualSense Deadzone**](https://github.com/Iziman127/ps5-dualsense-deadzone) – Deadzone filter for a drifting DualSense stick.
- [**GhostControl 8BitDo**](https://github.com/kh-mitya/ghostcontrol-8bitdo) – Xbox controllers through the 8BitDo USB Adapter 2 or by wire, as virtual DualSense pads.
- [**KBM Bridge**](https://github.com/coru182/PS5-KBM-Bridge) – Mouse and keyboard support for games that don't have it.
- [**octet**](https://github.com/sub0x00001/octet) – Controller adapters, receivers and USB pads as extra DualSense pads (8BitDo, Xbox 360 receiver, XInput, Switch Pro), up to 4.
- [**OmniPad**](https://github.com/diegobarbosaa/OmniPad-PS5) – Universal controller engine with a web dashboard: use other controllers as a DualSense.
- [**PoorDS4**](https://github.com/ItsBlurf/PoorDS4) – Use a wireless DualShock 4 in native PS5 games.
- [**RB4 Xbox Guitar**](https://github.com/brunocprado/PS5JB-RB4-XBOXGuitar) – Xbox 360 guitar adapters in Rock Band 4.
- [**Xbox 360 Wireless Receiver**](https://github.com/slashbot28/PS5-Xbox360-Wireless-Receiver) – Wireless Xbox 360 controllers and guitars through the PC wireless receiver.
- [**xpad**](https://github.com/Alexandre78500/xpad-ps5) – Wired Xbox One/Series controllers as a virtual DualSense, with hot-plug.
- [**YetAnotherControllerEnabler**](https://github.com/MegaCadeDev/YetAnotherControllerEnabler) – Lets a controller from another console play as a virtual DualSense.

### Audio & Bluetooth

- [**BlueBird**](https://github.com/jpemendonca/BlueBird) – Simple Bluetooth audio with a USB adapter.
- [**BlueV**](https://github.com/0xZ3n0x/BlueV) – Bluetooth audio: stream the console's sound to Bluetooth speakers and headphones, with a web page to pair them.
- [**Ghost-tooth UI**](https://github.com/rynmrde/Ghost-tooth-ui) – Bluetooth headset picker and Media-tab tile for ghost-toothAPI.
- [**HearBridge**](https://github.com/X-F1REBALL-X/HearBridge-PS5) – Game audio on any Bluetooth headphones or earbuds.
- [**HearBridge Browser**](https://github.com/X-F1REBALL-X/HearBridge-Browser) – Streams the console's audio to any browser on your network.
- [**librespot**](https://github.com/stupiditytries/librespot-ps5) – Spotify playing in the background while you game.
- [**N-Zik**](https://github.com/DevVeda/n-zik-ps5) – Listen to your N-Zik (YouTube Music) library while you play, controlled from your phone.
- [**NaviStation5**](https://github.com/ivanmzcom/navistation5) – Plays music from your Navidrome server.
- [**PlayPods**](https://github.com/FGGstore/FGG-PlayPods) – Game and system sound on a Bluetooth headset over the console's own Bluetooth, no dongle.
- [**PS5 Apple Music**](https://github.com/voidfnc/ps5apple) – Makes the Apple Music app work with your own Apple ID on a console signed out of PSN.
- [**SoloBridge**](https://github.com/hebiii994/ps5-solobridge) – Game and system audio through a Focusrite Scarlett Solo USB interface.
- [**Sono**](https://github.com/diyforfun/Sono-PS5) – Minimal Bluetooth audio with a one-page web UI, for the built-in chip or a USB adapter (Chinese UI).
- [**SoundBridge**](https://github.com/Xnos666/SoundBridge-PS5) – Streams game audio to a headset on your PC with about 50 ms delay.
- [**Spotless**](https://github.com/abhi245y/spotless) – Spotify playback on the console without PSN.

### Media & Apps

- [**BFplayer**](https://github.com/ItsBlurf/BFplayer) – Video player and media library with subtitles, multiple audio tracks and picture settings.
- [**BrowserPS5**](https://github.com/ramalhoboss/BrowserPS5) – A full, current web browser (WebKit with JavaScript JIT), driven with the DualSense.
- [**Nuvio**](https://theghostonline.dev/theghostonline/nuvio-ps5) – Nuvio as a PS5 app, with a 4K HDR player that uses the console's video hardware.
- [**PS Play**](https://github.com/MounirHero/PS-Play) – Media hub: DLNA receiver and browser, a Stremio client, IPTV/live TV and USB playback.
- [**Schatkamer**](https://github.com/sagacity/schatkamer) – Browse and play videos from the Beeld en Geluid Schatkamer archive.
- [**Visor**](https://github.com/bps2414/visor-ps5) – Mirrors a Meta Quest 2 headset to the TV over Wi-Fi, with no PC in between.
- [**VLC**](https://github.com/ZiZc3/VLC) – The VLC media player.
- [**XPS5**](https://github.com/ramalhoboss/XPS5) – X (Twitter) as an app: timelines, posting captures and notifications over your game.
- [**YouTube SponsorBlock**](https://github.com/MasterShivnath007/ytps5-sponsorblock) – Ad blocking and SponsorBlock for the official YouTube app.
- [**YouTube Update Blocker**](https://github.com/Forte500/ps5-youtube-update-blocker) – Blocks YouTube app updates by patching the app database (US/EU/JP).
- [**YouTube Update Blocker (Y2JB)**](https://github.com/Epinorr/y2jb-update-blocker) – Blocks YouTube app updates so the Y2JB jailbreak keeps working.

### Emulators

- [**Arcade Gallery**](https://github.com/zomavich-netizen/Arcade-PS5) – Arcade emulator with per-game save states and automatic screen orientation. No games or BIOS included.
- [**Beetle PCE**](https://github.com/MisterTemaki/beetlepcePS5) – PC Engine / TurboGrafx-16, SuperGrafx and PC Engine CD emulator (Beetle PCE).
- [**Breath of the Wild VR**](https://github.com/Papyszoo/botw-bettervr-ps5) – Plays your own Breath of the Wild dump in PS VR2 with Sense controllers, through BetterVR in Cemu. Experimental.
- [**Capy Mobile**](https://github.com/khalifa007/CapyMobile) – Java (J2ME) phone games emulator as a native app.
- [**Crux2**](https://github.com/Press5elect/Crux2) – PlayStation 2 emulator (PCSX2) with a Big Picture library, network shares, USB disc drives and RetroAchievements.
- [**CycleStation**](https://github.com/JJBurtenshaw/CycleStation-PS5) – Cycle-accurate Super Nintendo / Super Famicom emulator.
- [**EglantinePS5**](https://github.com/heydemoura/EglantinePS5) – Very experimental Nintendo Switch 2 emulator port.
- [**fceuxs5**](https://github.com/Richie133/fceuxs5) – NES emulator based on FCEUX.
- [**FinalBurn Neo**](https://github.com/MisterTemaki/fbneo-ps5) – Arcade emulator (FinalBurn Neo) as a native app.
- [**ForgeNX**](https://github.com/KernelForgeLabs/ProsperoEden-Switch-UI) – Nintendo Switch emulator based on ProsperoEden, with a redesigned launcher, themes and a game library.
- [**Furry5ZX**](https://github.com/RedHotBallBag/furry5zx-ps5) – ZX Spectrum emulator with USB keyboard support.
- [**Genesis Plus GX**](https://github.com/MisterTemaki/genplusgxPS5) – Mega Drive / Genesis, Sega CD, Master System and Game Gear emulator.
- [**MihawkOS**](https://github.com/mihawk-99/PS5_MihawkOS) – Windows-style homebrew desktop that runs 32- and 64-bit Windows games through its own Wine/Proton stack.
- [**Mupen64Plus PS5**](https://github.com/TheRealRetro/mupen64plus-ps5) – Nintendo 64 emulator (Mupen64Plus) with dynarec, rumble, a cover shelf and save states.
- [**OGBox**](https://github.com/Press5elect/OGBox) – Original Xbox emulator.
- [**PC5**](https://github.com/bornaradusin/PC5) – Launcher for your own PC games through Wine, DXVK and VKD3D-Proton, with covers, DualSense support, up to four players and a web page.
- [**PICO-8 for PS5**](https://github.com/RafaelNGP/pico8-ps5) – Loader that runs your own copy of PICO-8 (Linux build) as a native app.
- [**Playden**](https://github.com/leolobato/playden-ps5) – Runs your own Steam games on the PS5: sign in, download Windows games and play each through Wine as its own title.
- [**Porpoise**](https://github.com/elripalda/Porpoise-Dolphin-Emulator-for-PS5) – GameCube and Wii emulator (Dolphin) with a cover-flow library, box art and memory cards.
- [**PS5-ECAM**](https://github.com/premohq/PlayTendoh) – Wii U, 3DS, DS and Switch emulation (Cemu, Azahar, melonDS and Eden) behind one launcher.
- [**PS5SX2**](https://github.com/Swordpdf/PS5SX2) – PlayStation 2 emulator (PCSX2) with Vulkan, up to 6x resolution and settings from your phone. Bring your own BIOS.
- [**PS5X360**](https://github.com/BrinooTk/PS5X360) – Experimental Xbox 360 emulator (Xenia Canary) with DualSense input; this is its helper payload.
- [**PS64**](https://github.com/dantaipan/PS64) – Commodore 64 on the PS5: the built-in VICE emulator, or stream and control a C64 Ultimate, with Assembly64 search.
- [**PSFlyCast**](https://github.com/Press5elect/PSFlycast) – Dreamcast, NAOMI and Atomiswave emulator (Flycast) with a controller-only interface.
- [**PSGopher**](https://github.com/Press5elect/PSGopher) – Nintendo 64 emulator based on Gopher64.
- [**PSP5**](https://github.com/tsuramatsu1/psp5) – PSP emulator based on PPSSPP.
- [**PSSwanStation**](https://github.com/Press5elect/PSSwanStation) – PlayStation 1 emulator (SwanStation) with ES-DE themes, network shares, USB disc drives, CRT shaders and RetroAchievements.
- [**PSXS5**](https://github.com/SynoPiia/PSXS5) – PlayStation 1 emulator based on PCSX-ReARMed, with a cover-flow shelf, xBR upscaling, RetroAchievements and cheats.
- [**PX360**](https://github.com/suckerpunchjj/PX360) – Xbox 360 emulator, based on PS5X360 1.2.0.
- [**RetroArch**](https://github.com/mihawk-99/PS5_RetroArch) – RetroArch with cores for NES, SNES, GBA, Genesis, arcade, PSP, GameCube/Wii and PS2.
- [**RetroPapa**](https://github.com/zx0CF1/RetroPapaPS5-Beta) – Retro game front-end and emulator launcher.
- [**Ruffle Flash**](https://github.com/ZiZc3/Ruffle-Flash-PS5) – Flash player emulator (Ruffle).
- [**Seedee5**](https://github.com/mortaljinx/Seedee5) – Philips CD-i emulator with a cover-wheel library, NAS support and picture filters. Bring your own BIOS.
- [**Snes9x**](https://github.com/MisterTemaki/snes9xPS5) – Super Nintendo emulator (Snes9x) as a native app.
- [**Stella**](https://github.com/MisterTemaki/stellaPS5) – Atari 2600 emulator (Stella), plus Atari 5200, 7800 and Lynx.
- [**SwanStationPS5**](https://github.com/darkxex/SwanStationPS5) – PlayStation 1 emulator using the SwanStation core.
- [**TrinityX360**](https://github.com/grzegorz2047/TrinityX360) – Xbox 360 emulator (Xenia Canary, from PS5X360) adding phone-as-Kinect, 2x resolution, anti-aliasing and game fixes.
- [**TrinityXSX**](https://github.com/grzegorz2047/TrinityXSX) – Runtime and library for DRM-free PC/GOG and Xbox Series (GDK) games, with an on-console GOG installer, mouse and keyboard, and a web companion.
- [**TurboStation**](https://github.com/JJBurtenshaw/TurboStation-PS5) – PC Engine / TurboGrafx-16, CD-ROM² and SuperGrafx emulator.
- [**XPS360**](https://github.com/ZiZc3/XPS360) – Xbox 360 emulator based on Xenia Edge.
- [**XPSemu**](https://github.com/ZiZc3/XPSemu) – Original Xbox emulator based on xemu.
- [**YmirPS5**](https://github.com/Wamphyre/YmirPS5) – Sega Saturn emulator (Ymir) with USB disc drive support, Vulkan, FSR upscaling and frame generation, cheats and save states.
- [**YmirStation**](https://github.com/JJBurtenshaw/YmirStation-PS5) – Another port of the Ymir Sega Saturn emulator.

### Linux & Android

- [**Linux Flasher**](https://github.com/abrocoma/PS5-Linux-Flasher) – Writes a Linux image to a USB drive from the PS5 itself.
- [**Linux Loader 12.xx**](https://github.com/Wigglez-sudo/12.xx-linux-loader) – Linux loader for firmware 12.00 to 12.70 (Phat and Slim).
- [**M.2 Unmount**](https://github.com/shcheglovnd/ps5-m2unmount) – Keeps the M.2 drive unmounted so Linux on it needs no repair after use.
- [**PS5 Linux Loader**](https://github.com/ps5-linux/ps5-linux-loader) – Boots Linux on the PS5 using hypervisor exploits.
- [**PS5Droid**](https://github.com/aarvsn/PS5Droid) – Runs Android games on the console.

### Customisation

- [**App Title**](https://github.com/porhe911/App-Title) – Shows title IDs on games and apps, with placement and colours you choose.
- [**bayo.sh**](https://github.com/bayo-labs/bayo.sh) – Animated video wallpapers for the home screen, one per game if you like.
- [**Chinese Language Switch**](https://github.com/diyforfun/ps5-cn-home) – Switches Japanese consoles to Simplified or Traditional Chinese.
- [**Common FPS**](https://github.com/porhe911/Common-FPS-for-PS5) – Real-time FPS overlay for PS4 and PS5 games.
- [**Custom Notifications**](https://github.com/DavidAlex95/ps5_custom_notifications) – Shows lines from a text file as system notifications.
- [**DualSense Overlay**](https://github.com/erickdavestech/ps5-dualsense-overlay) – Shows the controller's buttons on screen.
- [**HomeHider**](https://github.com/Euphoric-Dev/HomeHider) – Edits app icons, backgrounds and names, hides apps and makes folders.
- [**Kabuki**](https://github.com/stupiditytries/kabuki-ps5) – Control-centre overlay that homebrew can add tiles to.
- [**LiveShell**](https://github.com/ZiZc3/LiveShell) – Animated backgrounds for the home screen.
- [**OrangeHUD**](https://github.com/0xZ3n0x/orangehud) – MangoHud-style performance overlay.
- [**PrefBar**](https://github.com/X1NONs/PrefBar) – In-game performance overlay.
- [**PS5 Theme**](https://github.com/Blaze414/ps5-theme) – Custom home screen themes: backgrounds, icons, sounds, fonts and music.
- [**Store Tile Hider**](https://github.com/freefelt/StoreTileHider-PS5) – Hides the PlayStation Store and All Apps tiles from the home screen.
- [**System Language (English US)**](https://github.com/owendswang/ps5-syslang) – Switches the system language; the repository has a payload for every language.
- [**TabShifter**](https://github.com/xvvulcanvx/PS5-TabShifter) – Moves apps between the Games and Media tabs and hides PSN tiles you don't use.
- [**Telemetry Overlay**](https://github.com/smoxa/ps5-new-overlay) – In-game hardware overlay with 12 live readings and a web settings page.
- [**Wallpaper Mod**](https://github.com/hgr9519/ps5-wallpaper-modd) – Changes system wallpapers (JPG, PNG, DDS) with backup and restore.
- [**Welcome Hub Activator**](https://github.com/ghost1372/WelcomeHubActivator) – Turns on the Welcome Hub.

### System & Maintenance

- [**Backup DB**](https://github.com/Storm21CH/PS5-BackupDB) – Copies the system database files to USB.
- [**Backup DB + User**](https://github.com/Storm21CH/PS5-BackupDbUser) – Copies the system database and user files to USB.
- [**Breeze**](https://github.com/MiladRTX/Breeze) – Custom fan curve with a web panel and home screen app, live temperatures and history.
- [**Browser appCache Remove**](https://github.com/Storm21CH/PS5_Browser_appCache_remove) – Removes the browser and User Guide app cache for all users.
- [**Browser Cache Remove**](https://github.com/Techsociology/ps5_appcache_remove) – Clears the web browser's cache, cookies and storage for every user.
- [**Cooling System Center**](https://github.com/strongt1me/ps5-cooling-system-center-pro) – Fan control and temperature monitoring with a browser app and a full-screen app.
- [**Date & Time Sync**](https://github.com/kerrdec97/ps5-date-time-sync) – Sets the system date and time from internet time servers.
- [**Disable HDCP**](https://github.com/Gl0ttis/ps5-disable-hdcp) – Turns HDCP off, for capture cards.
- [**Disk Space Analyzer**](https://github.com/igorwojda/ps5-disk-space-analyzer) – Shows what's using your storage.
- [**Fan Control**](https://github.com/owendswang/ps5-fan-control) – Keeps the fan temperature threshold you set.
- [**Garlic Worker**](https://git.etawen.dev/earthonion/garlic-worker) – Background helper for the Garlic tools.
- [**Hush**](https://github.com/disco-trooper/hush) – Turns off the continuous gameplay recording.
- [**KeepAwake**](https://github.com/mortyzip/KeepAwake) – Stops the console going into rest mode while downloads or tasks run.
- [**NP Fake Sign-in**](https://git.etawen.dev/earthonion/np-fake-signin) – Makes the console appear signed in to PSN, for apps that won't start otherwise.
- [**PS5 Cleanup**](https://github.com/xXBneutzerNameXx/PS5-Cleanup) – Cleans the console up like new, without reinstalling.
- [**PS5 Medic**](https://github.com/strongt1me/ps5-medic-ui-tool) – Checks the console, explains problems in plain language, and offers safe repairs.
- [**PS5 Signal**](https://github.com/Marice/ps5-signal) – Beep tunes and LED colour patterns for homebrew to use.
- [**PS5Diag**](https://github.com/tojala1998/PS5Diag) – Read-only hardware diagnostics, live monitoring and a full system report.
- [**System State Manager**](https://github.com/StonedModder/PS5-SystemStateManager) – Shutdown, reboot, rest mode and disc eject on demand.
- [**TM44**](https://github.com/StonedModder/TM44) – Puts the console into rest mode.

### Developer Tools

- [**Game State Lib**](https://github.com/StonedModder/ps-game-state-lib) – Detects which game is running and its state; also a C library.
- [**gdbsrv**](https://github.com/ps5-payload-dev/gdbsrv) – GDB server for debugging processes.
- [**klogsrv**](https://github.com/ps5-payload-dev/klogsrv) – Streams the kernel log over the network on port 3232.
- [**MemDBG**](https://github.com/seregonwar/MemDBG) – Memory debugging and inspection suite.
- [**PS5 DevTools**](https://github.com/griches/PS5_DevTools) – Records homebrew crashes with backtraces and graphs memory use, with a dashboard.
- [**ps5debug-NG**](https://github.com/Pharaoh2k/ps5debug-NG) – Debugger server for memory editing and debugging tools on a PC.
- [**ps5info**](https://github.com/Xtacy856X/ps5info) – Reports firmware, hardware, memory and process information.

## License

The list and the build script are MIT licensed (see `LICENSE`). Each payload belongs to its authors and has its own license; follow the links to their projects.
