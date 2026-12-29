<p align="center">
  <img src="packaging/logo/peace-musical-logo.png" width="136" alt="Peace Musical Logo">
</p>

<h1 align="center">Peace Musical</h1>

<p align="center">
  <strong>Ad-free music streaming, playlist sync, and audiophile DSP player for Android, Android TV &amp; Desktop.</strong><br>
  Maintained by <strong>Aditya Singh</strong> (<a href="https://github.com/aditya678i">@aditya678i</a>) · Latest Release: <strong>v2.0.17</strong> · License: <strong>GPLv3</strong>
</p>

<p align="center">
  <img src="packaging/logo/peace-musical-banner.png" width="540" alt="Peace Musical Banner">
</p>

---

## Download Peace Musical

| Platform | Download | Notes |
| :--- | :--- | :--- |
| **Android (Phone & Tablet, Android 8+)** | [Peace-Musical-2.0.17-Android.apk](https://github.com/aditya678i/peace-musical/releases/latest) | Signed ARM64 + ARMv7 universal APK with bundled FFmpeg &amp; Python `yt-dlp` |
| **All Releases &amp; OTA Updates** | [GitHub Releases](https://github.com/aditya678i/peace-musical/releases) | Built-in in-app updater checks `aditya678i/peace-musical` automatically |

---

## What Peace Musical Does

### Music Discovery &amp; Multi-Source Streaming
- **Full Catalog Without Accounts or Ads:** Home feed, Charts, New Releases, Moods, Search, Artists, Albums, and endless Radio Mixes powered by YouTube Music (`WEB_REMIX` catalog) and resolved via `NewPipeExtractor` with automatic Python `yt-dlp` fallback.
- **Playlist Import &amp; Cross-Service Sync:** Paste public playlist or album links from **Spotify, Apple Music, Deezer, Tidal, JioSaavn, Gaana, or YouTube**, or import Spotify GDPR JSON (`YourLibrary.json` / `Playlist1.json`), CSV, or plain text (`up to 10,000 tracks`). Peace Musical extracts track metadata and matches songs automatically against YouTube Music (or your local FLAC files).
- **True Lossless Sources:** Stream 24-bit live shows from the **Internet Archive (`etree` Concerts)**, filter FLAC stations across **50,000+ Radio Browser stations**, connect your own **Navidrome / OpenSubsonic** server (`format=raw`), or play local **FLAC, ALAC, WAV, AIFF, APE, WavPack, DSD, Opus, and MP3** files decoded by custom-built **FFmpeg**.

### Studio Sound Engine &amp; Audiophile Output
- **Custom Floating-Point DSP (`Dsp`):** 10-band graphic EQ + up to 12 Parametric bands (`Peak`, `LowShelf`, `HighShelf`, `LowPass`, `HighPass`) with `Headroom` peak protection so loud boosts never distort.
- **Headphone Calibration (`AutoEq`):** Load measured correction curves for **8,800+ headphone &amp; IEM models**.
- **Spatial &amp; Analog Effects:** Valve `Warmth` saturation, headphone `Crossfeed`, Schroeder/Freeverb `Room` acoustics, `8D Orbit`, vocal-reducing `Sing` mode, `Slowed` / `Nightcore`, and speed/pitch tuning.
- **Volume Matching &amp; Bit-Perfect USB DAC:** ITU-R BS.1770 `-14 LUFS` loudness normalization, gapless playback, up to 12-second equal-power crossfades, and mixer-bypassing **USB DAC Bit-Perfect Output** on Android 14+ (`ExactOutput`).

### Interface, Lyrics &amp; Integrations
- **Frosted Glass &amp; Artwork-Driven Palette:** Real-time HSL color extraction per track/album, `Haze` frosted glass surfaces, 3D touch tilt, and **Cover / Interactive Scratch Vinyl / 64-band FFT Orbit** player views.
- **Word-Synced Karaoke &amp; Offline Hinglish:** Fetches word-by-word &amp; line-synced lyrics via local `.lrc`, `LRCLIB`, YouTube Music, and `lyrics.ovh`, with **100% offline Hindi (Devanagari), Punjabi (Gurmukhi/Shahmukhi), and Urdu -&gt; Hinglish transliteration**.
- **Platform Features:** Android Auto + automatic Bluetooth Car Mode EQ switching, Lockscreen Player, Picture-in-Picture mini player, Home screen widget, 256 KB piecewise disk cache (`SongCache`), and background downloads with FFmpeg lossless cover &amp; `.lrc` tag embedding.
- **Zero Cloud Tracking:** Listening history (`plays.jsonl`), taste ranking (`Taste`), playlists, and backups stay strictly on your device. Supports DNS-over-HTTPS (`Cloudflare` / `Google`).

---

## Important Limitations

- **YouTube Music audio bitrate:** YouTube Music streams top out around ~128–160 kbps Opus/AAC. True lossless (`FLAC` / `24-bit`) comes from local files, Internet Archive concerts, FLAC radio streams, or your own Subsonic/Navidrome server.
- **Spotify / Apple links are metadata-only:** Pasting a Spotify/Apple URL extracts public track names and matches them on YouTube Music — private playlists and Spotify/Apple DRM streams cannot be played directly.

---

## Built-In OTA Auto-Updates

Peace Musical checks `https://api.github.com/repos/aditya678i/peace-musical/releases/latest` directly from inside the app (**Settings -&gt; App updates -&gt; Check now**, or **About -&gt; Look for a new version**), verifies the SHA-256 asset digest, and installs updates in place while preserving your library.

---

## Build from Source

Requires **JDK 17+** (or JDK 21 for Desktop) and the **Android SDK** (`compileSdk 37.2`):

```bash
# Android Phone & Tablet APK
./gradlew :android:assemblePhoneRelease

# Android TV APK
./gradlew :android:assembleTvRelease

# Desktop (Windows / Linux)
./gradlew -Pdesktop :desktop:run
```

---

## Credits &amp; License

- **Peace Musical** is maintained and customized by **Aditya Singh** ([@aditya678i](https://github.com/aditya678i)).
- Forked from [1-wave](https://github.com/xskysharma/1-wave) created by **Aakash Sharma**.
- Licensed under the **GNU General Public License v3.0 (GPLv3)** — see [LICENSE](LICENSE) and [licences/LICENCES.txt](licences/LICENCES.txt).
